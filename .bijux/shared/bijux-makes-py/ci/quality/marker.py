"""Invalidate old quality success and atomically publish a completed attempt."""
import argparse
import os
from pathlib import Path
import tempfile


def begin(path):
    path.unlink(missing_ok=True)


def complete(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    staged = None
    try:
        with tempfile.NamedTemporaryFile(prefix=path.name + '.', dir=path.parent, delete=False) as stream:
            staged = Path(stream.name)
            stream.write(b'OK\n')
            stream.flush()
            os.fchmod(stream.fileno(), 0o644)
            os.fsync(stream.fileno())
        os.replace(staged, path)
    finally:
        if staged is not None:
            staged.unlink(missing_ok=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=('begin', 'complete'))
    parser.add_argument('path', type=Path)
    arguments = parser.parse_args()
    try:
        {'begin': begin, 'complete': complete}[arguments.operation](arguments.path)
    except OSError as error:
        parser.exit(2, 'Quality marker unavailable: ' + str(error) + '\n')
