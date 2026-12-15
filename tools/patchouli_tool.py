#!/usr/bin/env python3
"""Extract / apply translatable text of Patchouli books (en_us -> ja_jp).
extract: patchouli_tool.py extract <books dir> <units.json>
  <books dir>/<origin>/assets/<ns>/patchouli_books/<book>/en_us/... (effective files)
apply:   patchouli_tool.py apply <books dir> <translations json files...> --out <resourcepack dir>"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import icons
TEXTKEYS = {'name', 'title', 'text', 'description', 'subtitle', 'landing_text', 'header'}
def is_text(v):
    return isinstance(v, str) and re.search(r'[A-Za-z]', v) and not re.fullmatch(r'[a-z0-9_.:/#-]+', v)
def walk(o, path, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in TEXTKEYS and is_text(v): out.append((path + [k], v))
            elif isinstance(v, (dict, list)): walk(v, path + [k], out)
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, path + [i], out)
def files(root):
    for dp, _, fs in os.walk(root):
        for f in sorted(fs):
            if f.endswith('.json') and '/en_us/' in os.path.join(dp, f).replace(os.sep, '/'):
                yield os.path.join(dp, f)
def rel_asset(p, root):
    r = os.path.relpath(p, root).replace(os.sep, '/')
    return r.split('/', 1)[1]  # strip origin
def extract(root, outp):
    units = {}
    for p in files(root):
        try: d = json.load(open(p, encoding='utf-8'))
        except Exception as e: print('skip', p, e); continue
        lst = []; walk(d, [], lst)
        for path, v in lst:
            units[rel_asset(p, root) + '|' + json.dumps(path)] = v
    json.dump(units, open(outp, 'w'), ensure_ascii=False, indent=0); print(len(units), 'units')
def setp(o, path, v):
    for k in path[:-1]: o = o[k]
    o[path[-1]] = v
def apply(root, trfiles, outdir):
    tr = {}
    for f in trfiles: tr.update(json.load(open(f, encoding='utf-8')))
    n = 0
    for p in files(root):
        ra = rel_asset(p, root)
        d = json.load(open(p, encoding='utf-8'))
        lst = []; walk(d, [], lst); hit = 0
        for path, v in lst:
            u = ra + '|' + json.dumps(path)
            if u in tr and tr[u] != v: setp(d, path, icons.repair(v, tr[u])); n += 1; hit += 1
        if not hit: continue  # nothing translated: Patchouli falls back to en_us
        dst = os.path.join(outdir, ra.replace('/en_us/', '/ja_jp/', 1))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        json.dump(d, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('applied', n)
if __name__ == '__main__':
    if sys.argv[1] == 'extract': extract(sys.argv[2], sys.argv[3])
    else:
        i = sys.argv.index('--out'); apply(sys.argv[2], sys.argv[3:i], sys.argv[i + 1])
