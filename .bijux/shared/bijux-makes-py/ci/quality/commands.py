"""Retain Python quality tool status and validate evidence before success claims."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

import complexity
import documentation


def prepare(kind, directory):
    directory.mkdir(parents=True, exist_ok=True)
    prefix = {'vulture': 'vulture', 'interrogate': 'interrogate', 'complexity': 'radon-json'}[kind]
    derived = {'vulture': (), 'interrogate': ('interrogate.offenders.txt',), 'complexity': ('radon-threshold.log',)}
    for name in derived[kind]:
        (directory / name).write_text('')
    result_path = directory / (prefix + '.result.json')
    result_path.write_text(json.dumps({'schema': 1, 'tool': kind, 'status': 'pending', 'tool_exit_code': None}) + '\n')
    stdout_path, stderr_path = [directory / (prefix + '.' + stream + '.txt') for stream in ('stdout', 'stderr')]
    stdout_path.write_bytes(b'')
    stderr_path.write_bytes(b'')
    return prefix, result_path, stdout_path, stderr_path


def execute(kind, directory, command, maximum=None):
    prefix, result_path, stdout_path, stderr_path = prepare(kind, directory)
    with stdout_path.open('wb') as output, stderr_path.open('wb') as errors:
        try:
            status = subprocess.run(command, stdout=output, stderr=errors).returncode
        except OSError as error:
            errors.write((str(error) + '\n').encode())
            status = 127
    stdout, stderr = stdout_path.read_bytes(), stderr_path.read_bytes()
    log = directory / ('interrogate.full.txt' if kind == 'interrogate' else 'vulture.log' if kind == 'vulture' else 'radon.json')
    if kind == 'vulture':
        with log.open('ab') as stream:
            stream.write(stdout + stderr)
    else:
        log.write_bytes(stdout)
    if stderr:
        sys.stderr.buffer.write(stderr)
    evidence = {'schema': 1, 'tool': kind, 'tool_exit_code': status, 'status': 'failed'}
    code = status if 0 < status <= 125 else 2
    try:
        if kind == 'vulture':
            if status:
                evidence['status'] = 'findings' if status == 3 else 'failed'
                print('Vulture reported findings.' if status == 3 else f'Vulture failed (exit {status}); no findings claim is available.')
            else:
                evidence['status'] = 'passed'
                message = '✔ Vulture: no dead code found.\n' if not (stdout + stderr).strip() else 'Vulture completed successfully; retained tool output.\n'
                with log.open('a') as stream:
                    stream.write(message)
                print(message, end='')
                code = 0
        elif kind == 'interrogate':
            offenders = directory / 'interrogate.offenders.txt'
            offenders.write_text('')
            if status not in {0, 1}:
                raise ValueError(f'Interrogate failed (exit {status}); coverage evidence is unavailable')
            files = documentation.interpret(stdout.decode())
            evidence['files'] = files
            findings = [row for row in files if row['missing']]
            if status and not findings:
                raise ValueError('Interrogate failed without a supported coverage decision')
            text = ''.join(f"  - {row['name']} ({row['coverage']:g}%)\n" for row in findings)
            offenders.write_text(text)
            evidence['status'] = 'findings' if status else 'passed'
            if text:
                print(text, end='')
            elif any(row['total'] for row in files):
                print('✔ All files 100% documented')
            else:
                print('Interrogate returned a valid empty documentation population.')
            code = status
        else:
            if status:
                raise ValueError(f'Radon JSON producer failed (exit {status}); no complexity decision is available')
            decisions = complexity.interpret(stdout.decode(), maximum)
            evidence['decisions'] = decisions
            evidence['status'] = 'findings' if any(row['exceeded'] for row in decisions) else 'passed'
            text = ''.join(f"{row['path']}:{row['line']}: {row['name']} ({row['complexity']}) {'exceeds' if row['exceeded'] else 'within'} maximum {maximum}\n" for row in decisions)
            (directory / 'radon-threshold.log').write_text(text)
            print(text, end='')
            code = 1 if evidence['status'] == 'findings' else 0
    except (ValueError, UnicodeError, RecursionError) as error:
        evidence.update(status='invalid' if status == 0 else 'failed', error=str(error))
        print(str(error), file=sys.stderr)
        code = 2
    result_path.write_text(json.dumps(evidence, indent=2, sort_keys=True) + '\n')
    return code


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kind', choices=('vulture', 'interrogate', 'complexity'))
    parser.add_argument('--directory', required=True, type=Path)
    parser.add_argument('--maximum', type=int)
    parser.add_argument('--prepare-only', action='store_true')
    boundary = sys.argv.index('--') if '--' in sys.argv else len(sys.argv)
    args = parser.parse_args(sys.argv[1:boundary])
    command = sys.argv[boundary + 1:]
    if args.prepare_only and (args.kind != 'complexity' or command):
        parser.error('only complexity preparation without a tool command is supported')
    if not args.prepare_only and (not command or (args.kind == 'complexity' and (args.maximum is None or args.maximum < 0))):
        parser.error('a tool command and nonnegative complexity maximum are required')
    try:
        if args.prepare_only:
            prepare(args.kind, args.directory)
            raise SystemExit(0)
        raise SystemExit(execute(args.kind, args.directory, command, args.maximum))
    except OSError as error:
        parser.exit(2, 'Quality evidence unavailable: ' + str(error) + '\n')
