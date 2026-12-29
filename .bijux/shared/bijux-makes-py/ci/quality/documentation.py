"""Validate Interrogate table evidence before describing documentation coverage."""
import math
import re


def interpret(body):
    header = False
    files = []
    total = None
    for line in body.splitlines():
        if not line.strip().startswith('|'):
            continue
        columns = [item.strip() for item in line.strip().split('|')[1:-1]]
        if columns == ['Name', 'Total', 'Miss', 'Cover', 'Cover%']:
            header = True
            continue
        if not header:
            continue
        if header and len(columns) == 5 and all(re.fullmatch(r'[-:]+', item) for item in columns):
            continue
        if len(columns) != 5:
            raise ValueError('unsupported Interrogate table header or row')
        name, count, missing, covered, percent = columns
        if (not name or any(not re.fullmatch(r'[0-9]+', item) for item in (count, missing, covered))
                or not re.fullmatch(r'[0-9]+(?:\.[0-9]+)?%', percent)):
            raise ValueError('malformed Interrogate coverage row')
        count, missing, covered = map(int, (count, missing, covered))
        coverage = float(percent[:-1])
        precision = len(percent[:-1].partition('.')[2])
        tolerance = .5 * 10 ** -precision + 1e-9
        if (not math.isfinite(coverage) or not 0 <= coverage <= 100 or missing + covered != count
                or (count and abs(coverage - 100 * covered / count) > tolerance)
                or (not count and coverage not in {0, 100})):
            raise ValueError('inconsistent Interrogate counts or percentage')
        row = {'name': name, 'total': count, 'missing': missing, 'covered': covered, 'coverage': coverage}
        if name == 'TOTAL':
            if total is not None:
                raise ValueError('duplicate Interrogate total')
            total = row
        else:
            if name in {item['name'] for item in files}:
                raise ValueError('duplicate Interrogate file')
            files.append(row)
    if not header or total is None or (not files and total['total'] != 0):
        raise ValueError('Interrogate did not provide a complete supported table')
    if total is not None and any(total[key] != sum(row[key] for row in files) for key in ('total', 'missing', 'covered')):
        raise ValueError('Interrogate aggregate differs from file rows')
    return files
