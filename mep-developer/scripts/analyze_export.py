#!/usr/bin/env python3
"""Classify Production apps in a legacy MEP / Cloud Inventory tenant export.

Usage: python3 -I analyze_export.py <export_dir> <out_dir> [--as-of YYYY-MM-DD] [--twins twins.json]

Reads AppData/dsicfgApps.xml, item History files, roles, users (last logon and logon app only;
password fields are never read out), AIM sessions and menu JSON. Writes production_apps.csv/.json.
Tune DSI_PKG and copy_candidates() to the tenant; --twins maps custom IDs to their DSI original
where the name rule does not find it.
"""
import argparse, collections, csv, datetime, glob, json, os, re
import xml.etree.ElementTree as ET

FOLDER = {'ClientApp': 'ClientApps', 'ClientSubApp': 'ClientSubApps', 'Form': 'Forms', 'Include': 'Includes',
          'ServiceDefinition': 'ServiceDefinitions', 'Table': 'Tables', 'WireApp': 'WireApps',
          'FormComponent': 'FormComponents', 'DataObject': 'DataObjects', 'BusinessRule': 'BusinessRules',
          'StyleGroup': 'StyleGroups', 'File': 'Files'}
# Project names of DSI release/hotfix packages. Extend per tenant after looking at upload projects.
DSI_PKG = re.compile(r'^(\d{4}_\d+_|_ADCF_StandardForms|EPP_WS_|QFE)', re.I)
EXCLUDED_REF_TYPES = {'ConfigElement', 'File', 'StyleGroup', 'DBTable', 'DBView'}
FRAMEWORK_NOISE = {'_T_ADCF_TEMP_TABLE', '_T_ADCF_DD3', '_T_ADCF_DD4', '_T_ADCF_DD5'}


def load_json(path):
    if not os.path.exists(path):
        return {}
    with open(path, encoding='utf-8-sig') as f:
        return json.load(f)


def load_history(appdata):
    hist = {}
    for t, folder in FOLDER.items():
        for f in glob.glob(os.path.join(appdata, folder, '*.xml')):
            try:
                r = ET.parse(f).getroot()
            except ET.ParseError:
                continue
            if r.tag != 'History':
                continue
            levels = {}
            for pl in r.findall('PromotionLevel'):
                levels[pl.get('id')] = [dict(
                    version=float(v.get('version') or 0), action=v.get('action'), user=v.get('user'),
                    comment=v.get('comment') or '', project=v.get('projectid') or '', dt=v.get('datetime') or '',
                    refs=[(x.get('type'), x.get('id'), x.get('version')) for x in v.findall('Ref')]) for v in pl]
            hist[(r.get('type'), r.get('id'))] = levels
    return hist


def menu_index(tree):
    idx = {}

    def walk(n, path):
        if isinstance(n, dict):
            here = path + '/' + str(n.get('Title', ''))
            if n.get('Url') and not str(n['Url']).startswith(('http', '~')):
                idx.setdefault(n['Url'], []).append(here)
            for k, v in n.items():
                if k == 'Children' and v:
                    for c in v:
                        walk(c, here)
                elif isinstance(v, (dict, list)):
                    walk(v, path)
        elif isinstance(n, list):
            for c in n:
                walk(c, path)
    walk(tree, '')
    return idx


def copy_candidates(i):
    """Possible DSI originals for a custom ID. Adjust to the tenant's naming habits."""
    return [re.sub(r'^CUST_CL_', '_CL_', i), re.sub(r'^CUST_FST_', '_CL_FST_', i), re.sub(r'^CUST_', '_CL_', i),
            re.sub(r'^CUST_', '_', i), '_' + i]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('export_dir'); ap.add_argument('out_dir')
    ap.add_argument('--as-of', default=datetime.date.today().isoformat())
    ap.add_argument('--twins', help='JSON {custom_id: dsi_original_id}')
    a = ap.parse_args()
    D, OUT = a.export_dir, a.out_dir
    A = os.path.join(D, 'AppData')
    os.makedirs(OUT, exist_ok=True)
    twins_override = load_json(a.twins) if a.twins else {}
    hist = load_history(A)

    def entry(t, i, v):
        for e in hist.get((t, i), {}).get('Develop', []):
            if e['version'] == float(v):
                return e
        return None

    def refstate(t, i, v):
        e = entry(t, i, v)
        if e is None:
            return 'unknown'
        if e['action'] == 'Check-in':
            return 'checkin'
        if e['action'] == 'Upload':
            if DSI_PKG.match(e['project']):
                return 'dsi'
            prior = [x for x in hist[(t, i)].get('Develop', []) if x['action'] == 'Check-in' and x['version'] < e['version']]
            return 'checkin' if prior else 'custompkg'
        return 'unknown'

    apps_cfg = ET.parse(os.path.join(A, 'dsicfgApps.xml')).getroot().find('ClientApps')
    levels = {p.get('id'): {x.get('id'): x for x in p} for p in apps_cfg}
    all_ids = {k for p in levels.values() for k in p} | {os.path.basename(f)[:-4] for f in glob.glob(os.path.join(A, 'ClientApps', '*.xml'))}
    top = 'Production' if 'Production' in levels else list(levels)[-1]

    role_apps = collections.defaultdict(set)
    roles_path = os.path.join(D, 'dsicfgRoles.xml')
    if os.path.exists(roles_path):
        for role in ET.parse(roles_path).getroot().findall('Role'):
            for ca in role.findall('ClientApps/ClientApp'):
                if any(p.get('id') == top for p in ca.findall('PromoLevel')):
                    role_apps[ca.get('id')].add(role.get('id'))

    cutoff = (datetime.date.fromisoformat(a.as_of) - datetime.timedelta(days=90)).isoformat()
    role_users = collections.defaultdict(lambda: [0, 0]); logon = collections.Counter()
    users_path = os.path.join(D, 'dsicfgUsers.xml')
    if os.path.exists(users_path):
        for u in ET.parse(users_path).getroot().findall('User'):  # only roles, lastlogon, logonapp are read
            if u.get('disabled') == 'true':
                continue
            recent = (u.get('lastlogon') or '')[:10] >= cutoff
            for r in u.findall('Roles/Role'):
                role_users[r.text][0] += 1; role_users[r.text][1] += recent
            la = u.find('logonapp')
            if la is not None and la.get('appid') and la.get('promotionlevelid') == top:
                logon[la.get('appid')] += 1

    desk = menu_index(load_json(os.path.join(D, f'NavigationLinks_{top}_{top}.json')))
    mobile = menu_index(load_json(os.path.join(D, 'CloudInventoryNavigationLinks.json')))
    aim = {}
    aim_path = os.path.join(D, 'dsicfgAutomatedInterface.xml')
    if os.path.exists(aim_path):
        for s in ET.parse(aim_path).getroot().iter('Session'):
            if s.get('promotionlevel') == top:
                aim[s.get('clientappid')] = f"{s.get('description')} (last run {(s.get('whenlastrun') or '')[:10]})"

    def twin(i):
        if i in twins_override:
            return twins_override[i]
        for c in copy_candidates(i):
            if c != i and c in all_ids:
                return c
        return ''

    rows = []
    for aid, app in sorted(levels[top].items()):
        pv = float(app.get('version')); h = hist.get(('ClientApp', aid), {})
        blk = [v for v in h.get(top, []) if v['version'] == pv]
        refs = blk[-1]['refs'] if blk else []
        custom, susp, fw = [], [], []
        for t, i, v in refs:
            if t in EXCLUDED_REF_TYPES:
                continue
            st = refstate(t, i, v)
            if i in FRAMEWORK_NOISE and st == 'checkin':
                fw.append(i); continue
            if st == 'checkin':
                custom.append(f'{t}:{i} v{v} (edited in tenant)')
            elif st == 'custompkg':
                e = entry(t, i, v)
                susp.append(f"{t}:{i} v{v} (from package {e['project'] if e else '?'})")
        dev = h.get('Develop', [])
        ci = [v for v in dev if v['action'] == 'Check-in' and v['version'] <= pv]
        tw = '' if aid.startswith('_') else twin(aid)
        if aid.startswith('_'):
            cls = ('DSI app edited in place' if ci else 'DSI app (pristine) calling customer-edited items' if custom
                   else 'DSI app (pristine) using out-of-band patched DSI items' if susp else 'DSI app, pristine')
        elif re.match(r'^(z|zz)', aid, re.I) or 'TEST' in aid.upper():
            cls = 'Test / scratch app'
        else:
            cls = 'Custom copy of DSI app' if tw else 'Net-new custom app'
        ev = []
        if role_apps.get(aid):
            ev.append('roles: ' + ', '.join(f'{r} ({role_users[r][0]} active users, {role_users[r][1]} logged on <90d)' for r in sorted(role_apps[aid])))
        if aid in desk: ev.append('desktop menu: ' + '; '.join(desk[aid]))
        if aid in mobile: ev.append('mobile menu: ' + '; '.join(mobile[aid]))
        if aid in aim: ev.append('AIM: ' + aim[aid])
        if logon.get(aid): ev.append(f'logon app for {logon[aid]} users')
        comments = [f"v{v['version']:g} {v['dt'][:10]}: {v['comment'][:140]}" for v in ci if v['comment']]
        rows.append(dict(
            app=aid, description=app.get('description'), top_version=pv,
            promoted=(blk[-1]['dt'][:10] if blk else app.get('datetime')), classification=cls, dsi_original=tw,
            checkins_in_tenant=len(ci), first_checkin=(ci[0]['dt'][:10] if ci else ''),
            usage='Active' if ev else 'Promoted only (no role/menu/AIM/logon link found)', usage_evidence=' | '.join(ev),
            custom_dependencies=len(custom), custom_dependency_list='; '.join(custom),
            suspect_underscore_dependencies='; '.join(susp), framework_edits=','.join(sorted(set(fw))),
            first_history_entry=(f"v{dev[0]['version']:g} {dev[0]['action']} {dev[0]['dt'][:10]} {dev[0]['comment'][:80]}" if dev else ''),
            change_log=' || '.join(comments[-8:])))

    if not rows:
        print('No apps found at', top); return
    with open(os.path.join(OUT, 'production_apps.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with open(os.path.join(OUT, 'production_apps.json'), 'w', encoding='utf-8') as f:
        json.dump(rows, f, indent=1)
    for k, v in sorted(collections.Counter((r['classification'], r['usage']) for r in rows).items()):
        print(v, *k, sep='\t')


if __name__ == '__main__':
    main()
