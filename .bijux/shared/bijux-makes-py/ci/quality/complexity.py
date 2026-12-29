"""Interpret supported Radon blocks, reconciling repeated class methods."""
import json


def unique(rows):
    result = {}
    for key, value in rows:
        if key in result:
            raise ValueError('duplicate Radon JSON key: ' + key)
        result[key] = value
    return result


def interpret(body, maximum):
    value = json.loads(body, object_pairs_hook=unique)
    if not isinstance(value, dict):
        raise ValueError('Radon output must map source paths to block lists')
    decisions = {}
    blocks = {}

    def visit(path, row, parent='', class_name=None):
        if (not isinstance(row, dict) or not isinstance(row.get('type'), str)
                or row['type'] not in {'class', 'function', 'method'}):
            raise ValueError('unsupported Radon block')
        kind = row['type']
        if (not isinstance(row.get('name'), str) or not row['name']
                or any(type(row.get(key)) is not int or row[key] < minimum
                       for key, minimum in [('complexity', 1), ('lineno', 1), ('endline', 1), ('col_offset', 0)])
                or row['endline'] < row['lineno']
                or not isinstance(row.get('rank'), str) or row['rank'] not in {'A', 'B', 'C', 'D', 'E', 'F'}):
            raise ValueError('invalid Radon block identity or score')
        if kind == 'method':
            if not isinstance(row.get('classname'), str) or not row['classname']:
                raise ValueError('Radon method lacks its class identity')
            if class_name is not None and row['classname'] != class_name:
                raise ValueError('Radon method disagrees with its containing class')
            name = row['classname'] + '.' + row['name']
        else:
            name = parent + '.' + row['name'] if parent else row['name']
        key = (path, kind, row['lineno'], row['col_offset'])
        if key in blocks and blocks[key] != row:
            raise ValueError('conflicting repeated Radon block population')
        blocks[key] = row
        if kind != 'class':
            item = {'path': path, 'kind': kind, 'name': name, 'line': row['lineno'],
                    'endline': row['endline'], 'complexity': row['complexity'],
                    'rank': row['rank'], 'exceeded': row['complexity'] > maximum}
            if key in decisions and decisions[key] != item:
                raise ValueError('conflicting repeated Radon block identity')
            decisions[key] = item
        for field in ('methods', 'closures'):
            children = row.get(field, [])
            if not isinstance(children, list) or (field == 'methods' and kind != 'class' and children):
                raise ValueError('unsupported Radon child block population')
            for child in children:
                if field == 'methods' and (not isinstance(child, dict) or child.get('type') != 'method'):
                    raise ValueError('Radon class child is not a method')
                visit(path, child, name, row['name'] if field == 'methods' else None)

    for path, rows in value.items():
        if not path or not isinstance(rows, list):
            raise ValueError('Radon source population is unavailable or unsupported')
        for row in rows:
            visit(path, row)
    return sorted(decisions.values(), key=lambda row: (row['path'], row['line'], row['kind'], row['name']))
