#!/usr/bin/env python3
"""Inventory MEP .package files (or folders already extracted from them) without installing them.

usage: python3 -I read_packages.py OUT_DIR PACKAGE_OR_FOLDER [...]

A .package is a zip. The manifest and the ConfigElement files are plain XML and readable.
App, subapp and form files are encrypted: read their logic from an App Studio tenant instead.

Writes to OUT_DIR:
  items.csv      every item, type, version and the package it came from
  config.json    each configuration element at its HIGHEST version: type, default, options, levels
  app_config.json  package -> configuration elements in its manifest (one package per app = app -> settings)
and prints items that appear in several packages at different versions.
"""
import csv, json, os, sys, zipfile, collections
import xml.etree.ElementTree as ET


def files(src):
    if os.path.isdir(src):
        for root, _, names in os.walk(src):
            for n in names:
                p = os.path.join(root, n)
                if n.endswith(('.manifest', '.ConfigElement')):
                    with open(p, 'rb') as f:
                        yield n, f.read()
    else:
        with zipfile.ZipFile(src) as z:
            for n in z.namelist():
                if n.endswith(('.manifest', '.ConfigElement')):
                    yield os.path.basename(n), z.read(n)


def unq(s):
    s = (s or '').strip()
    return s[1:-1] if len(s) > 1 and s[0] == s[-1] == '"' else s


def main(out, sources):
    items, cfg, app_cfg = [], {}, {}
    for src in sources:
        name = os.path.basename(src.rstrip('/\\'))
        for n, raw in files(src):
            root = ET.fromstring(raw.decode('utf-8-sig'))
            if n.endswith('.manifest'):
                its = [(i.get('id'), i.get('type'), i.get('version')) for i in root.iter('Item')]
                items += [(name,) + i for i in its]
                app_cfg[name] = sorted({i for i, t, _ in its if t == 'ConfigElement'})
                continue
            for b in root.iter('ConfigElementBase'):
                k, v = b.get('id'), int(b.get('version') or 0)
                if k in cfg and v < cfg[k]['version']:
                    continue
                a = b.attrib
                cfg[k] = dict(id=k, version=v, type=a.get('type'), description=unq(a.get('description')),
                              help=unq(a.get('helptext')), category=unq(a.get('category')),
                              default=unq(a.get('defaultvalue')), level=a.get('valuelevel'),
                              per_environment=a.get('environmentspecific') == 'true',
                              per_app=a.get('applicationspecific') == 'true',
                              user_override=a.get('allowuseroverride') == 'true',
                              options=[[unq(c.get('id')), unq(c.get('value'))] for c in b.iter() if c.tag.endswith('Item')]
                              or [[x, unq(a[x])] for x in ('onvalue', 'offvalue') if x in a])
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'items.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['package', 'id', 'type', 'version']); w.writerows(items)
    json.dump(cfg, open(os.path.join(out, 'config.json'), 'w'), indent=1)
    json.dump(app_cfg, open(os.path.join(out, 'app_config.json'), 'w'), indent=1)
    vers = collections.defaultdict(set)
    for _, i, t, v in items:
        vers[(t, i)].add(v)
    print('items by type:', dict(collections.Counter(t for t, _ in vers)))
    print('configuration elements:', len(cfg))
    for (t, i), v in sorted(vers.items()):
        if len(v) > 1:
            print('several versions across packages:', t, i, sorted(v))


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2:])
