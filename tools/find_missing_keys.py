#!/usr/bin/env python3
"""Find attribute translation keys that mod code uses but that no language file defines.
usage: find_missing_keys.py <jars dir> <merged.json> <vanilla en_us.json>
Checks (1) full keys "attribute.xxx.yyy" in class constant pools and (2) "prefix." + identifier
combinations for classes that build keys by concatenation."""
import zipfile, io, os, re, json, sys
jars, merged, van = sys.argv[1:4]
M = json.load(open(merged))
known = {k for d in M['en'].values() for k in d} | {k for d in M['ja'].values() for k in d} | set(json.load(open(van)))
STR = re.compile(rb'\x01\x00(.)([\x20-\x7e]+)', re.S)
def strs(data): return [m.group(2)[:m.group(1)[0]].decode('ascii', 'ignore') for m in STR.finditer(data)]
missing = {}
STOP = {'this', 'register', 'attribute', 'init', 'name', 'base', 'min', 'max', 'value', 'values', 'entry', 'all',
        'put', 'get', 'add', 'tracked', 'fallback', 'builder', 'syncable', 'metafactory', 'invoke', 'apply',
        'iterator', 'next', 'equals', 'bootstrap', 'clone', 'curve', 'tag', 'school', 'color', 'generic', 'minecraft'}
def scan(z, origin, d=0):
    for n in z.namelist():
        if n.endswith('.jar') and d < 4:
            try: scan(zipfile.ZipFile(io.BytesIO(z.read(n))), origin, d + 1)
            except Exception: pass
        elif n.endswith('.class'):
            ss = strs(z.read(n))
            for s in ss:
                if re.fullmatch(r'attribute\.[a-z0-9_]+(\.[a-z0-9_]+)+', s) and s not in known:
                    missing[s] = origin
            prefixes = [s for s in ss if re.fullmatch(r'attribute\.(name\.)?[a-z0-9_]+\.', s)]
            ids = [s for s in ss if re.fullmatch(r'[a-z][a-z0-9_]{2,}', s)]
            for p in prefixes:
                hits = [i for i in ids if p + i in known]
                if hits:  # the class does build keys this way: report its other attribute-like ids
                    for i in ids:
                        if (p + i not in known and i not in STOP and i not in p.split('.')
                                and not i.startswith(('method_', 'field_', 'class_'))):
                            missing.setdefault(p + i, origin + ' (concat, verify)')
for f in sorted(os.listdir(jars)):
    try: scan(zipfile.ZipFile(os.path.join(jars, f)), f)
    except Exception: pass
for k, o in sorted(missing.items()): print(k, '\t', o)
