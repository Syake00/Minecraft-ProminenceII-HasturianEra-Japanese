#!/usr/bin/env python3
"""Apply Japanese translations to player-visible config text.
usage: apply_config.py <original overrides dir> <output overrides dir>"""
import sys, os, re, json, shutil
sys.path.insert(0, os.path.dirname(__file__))
from config_translations import FANCYMENU, TIPS, STARTERKIT, MEMORY, ALLTHETRIMS
src, dst = sys.argv[1], sys.argv[2]
def out(rel):
    p = os.path.join(dst, rel); os.makedirs(os.path.dirname(p), exist_ok=True); return p
# FancyMenu layouts
fm = os.path.join(src, 'config/fancymenu/customization')
KEYS = ('source', 'label', 'description', 'slider_label')
for f in sorted(os.listdir(fm)):
    lines = open(os.path.join(fm, f), encoding='utf-8').read().split('\n')
    changed = 0
    for i, l in enumerate(lines):
        m = re.match(r'^(\s*)(%s) = (.*)$' % '|'.join(KEYS), l)
        if m and m.group(3) in FANCYMENU:
            lines[i] = f'{m.group(1)}{m.group(2)} = {FANCYMENU[m.group(3)]}'; changed += 1
    if changed:
        open(out(f'config/fancymenu/customization/{f}'), 'w', encoding='utf-8').write('\n'.join(lines))
        print('fancymenu', f, changed)
# tips
t = open(os.path.join(src, 'config/fancymenu/assets/tips.txt'), encoding='utf-8').read().split('\n')
miss = [l for l in t if l.strip() and l not in TIPS]
assert not miss, miss
open(out('config/fancymenu/assets/tips.txt'), 'w', encoding='utf-8').write('\n'.join(TIPS.get(l, l) for l in t))
# starterkit
for f, v in STARTERKIT.items():
    open(out(f'config/starterkit/descriptions/{f}'), 'w', encoding='utf-8').write(v)
# memorysettings / allthetrims
d = json.load(open(os.path.join(src, 'config/memorysettings.json'), encoding='utf-8'))
d['earlyWarningMinimumMemory']['earlyWarningMinimumMemory'] = MEMORY
json.dump(d, open(out('config/memorysettings.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
d = json.load(open(os.path.join(src, 'config/allthetrims.json'), encoding='utf-8'))
d['trim_registry_mismatch_message'] = ALLTHETRIMS
json.dump(d, open(out('config/allthetrims.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('configs done')
