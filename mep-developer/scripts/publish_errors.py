#!/usr/bin/env python3
"""Group the errors from an App Studio "Publish Results" dialog by root cause.

usage: python3 -I publish_errors.py results.txt     (text from the dialog's Copy to clipboard)
"""
import re, sys, collections

tables, functions, derived, other, warn = (collections.Counter() for _ in range(5))
for line in open(sys.argv[1], encoding='utf-8', errors='replace'):
    line = line.strip()
    if 'Warning:' in line:
        warn[line.split('Warning:', 1)[1].strip()] += 1
    if 'Error:' not in line:
        continue
    m = re.search(r'registered table (\S+) in environment (\S+?)\.?$', line)
    f = re.search(r'Failed to get function call definition\.?\[([^\]]+)\]', line)
    if m:
        tables[f'{m[1]} ({m[2]})'] += 1
    elif f:
        functions[f[1]] += 1
    elif 'does not support fields' in line:
        derived[line.split('Error:', 1)[1].strip()] += 1
    else:
        other[line.split('Error:', 1)[1].strip()] += 1
n = sum(map(lambda c: sum(c.values()), (tables, functions, derived, other)))
print(f'{n} errors, {sum(warn.values())} warnings')
for title, c in (('Unregistered tables', tables), ('Unregistered functions', functions),
                 ('Formula errors, usually a side effect of an unregistered function', derived),
                 ('Other errors: read these first', other), ('Warnings', warn)):
    if c:
        print(f'\n{title}: {len(c)}')
        for k, v in c.most_common():
            print(f'  {v:>3}  {k}')
