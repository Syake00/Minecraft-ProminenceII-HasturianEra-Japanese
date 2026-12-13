#!/usr/bin/env python3
"""Build the Japanese translation outputs from the working data.

usage: build.py <work dir> <repo dir>

<work dir> must contain (produced by the extraction / translation pipeline):
  merged.json        merged effective en_us / ja_jp of every namespace in the pack
  todo.json          keys missing a Japanese translation
  harvest_mr.json    official ja_jp strings harvested from newer mod versions
  dups.json          identical-English de-duplication map
  chipped_parse.json Chipped block id -> (base block, variant descriptor)
  out/<chunk>/*.json translated units
  quest_units.json   extracted quest strings
  vanilla/ja_jp.json vanilla 1.20.1 Japanese
  ws/overrides       original modpack overrides
Writes:
  <repo>/resourcepack/ProminenceII-Japanese/assets/<ns>/lang/ja_jp.json
  <repo>/overrides/config/ftbquests/... and overrides/config/config/ftbquests/...
"""
import json, os, re, sys, glob, shutil, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from manual_overrides import MANUAL, UPSTREAM_MISSING

W, R = sys.argv[1], sys.argv[2]
M = json.load(open(f'{W}/merged.json'))
EN, JA = M['en'], M['ja']
todo = json.load(open(f'{W}/todo.json'))
harv = json.load(open(f'{W}/harvest_mr.json'))
dups = json.load(open(f'{W}/dups.json'))
van_ja = json.load(open(f'{W}/vanilla/ja_jp.json'))

tr = {}
for f in sorted(glob.glob(f'{W}/out/*/*.json')):
    tr.update(json.load(open(f, encoding='utf-8')))

PUA = re.compile('[-\U000f0000-\U0010ffff]')
issues = collections.Counter()

def fix_json_wrap(en, ja):
    """Agents sometimes wrapped plain text like "[Click]" into a JSON array; unwrap."""
    try:
        json.loads(en)
        return ja
    except Exception:
        pass
    try:
        j = json.loads(ja)
        if isinstance(j, list) and len(j) == 1 and isinstance(j[0], str):
            issues['unwrapped_json'] += 1
            return j[0]
    except Exception:
        pass
    return ja

def check_pua(en, ja, where):
    a, b = sorted(PUA.findall(en)), sorted(PUA.findall(ja))
    if a != b:
        issues['pua_mismatch'] += 1
        print('PUA mismatch', where, repr(en[:80]), repr(ja[:80]))

# ---------------- language files ----------------
out = collections.defaultdict(dict)
for ns, d in harv.items():
    for k, v in d.items():
        out[ns][k] = v
for uid, ja in tr.items():
    if '|' not in uid or uid.startswith('variant|'):
        continue
    ns, k = uid.split('|', 1)
    en = EN.get(ns, {}).get(k)
    if en is None:
        continue
    ja = fix_json_wrap(en, ja)
    if sorted(PUA.findall(en)) != sorted(PUA.findall(ja)) and not PUA.sub('', en).strip():
        ja = en  # icon-only string (custom font glyphs): keep as is
    check_pua(en, ja, uid)
    out[ns][k] = ja
    for other in dups.get(uid, []):
        ons, ok = other.split('|', 1)
        out[ons][ok] = ja

# Chipped: base material + variant descriptor
cp = json.load(open(f'{W}/chipped_parse.json'))
def tidy_variant(v):
    v = v.replace('ライト・', '淡色・').replace('ダーク・', '濃色・')
    v = re.sub(r'の$', '', v) if len(v) > 2 else v
    v = v.replace('の・', '・')
    return v
for bid, (base, rem) in cp['res'].items():
    var = tr.get('variant|' + rem)
    bja = van_ja.get(f'block.minecraft.{base}')
    k = f'block.chipped.{bid}'
    if k not in EN['chipped'] or not var or not bja:
        issues['chipped_unresolved'] += 1
        continue
    out['chipped'][k] = f'{bja}（{tidy_variant(var)}）'

for ns, d in MANUAL.items():
    out[ns].update(d)
for ns, d in UPSTREAM_MISSING.items():
    out[ns].update({k: ja for k, (en, ja) in d.items()})

# coverage report
missing_total = 0
for ns, d in todo.items():
    miss = [k for k in d if k not in out.get(ns, {})]
    if miss:
        missing_total += len(miss)
        print(f'STILL MISSING {ns}: {len(miss)} e.g. {miss[:3]}')

rp = f'{R}/resourcepack/ProminenceII-Japanese'
if os.path.isdir(f'{rp}/assets'):
    shutil.rmtree(f'{rp}/assets')
nkeys = 0
for ns, d in sorted(out.items()):
    order = list(EN.get(ns, {}).keys())
    pos = {k: i for i, k in enumerate(order)}
    items = sorted(d.items(), key=lambda kv: pos.get(kv[0], 10**9))
    p = f'{rp}/assets/{ns}/lang/ja_jp.json'
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(dict(items), f, ensure_ascii=False, indent=2)
        f.write('\n')
    nkeys += len(items)
for ns, d in UPSTREAM_MISSING.items():
    p = f'{rp}/assets/{ns}/lang/en_us.json'
    with open(p, 'w', encoding='utf-8') as f:
        json.dump({k: en for k, (en, ja) in d.items()}, f, ensure_ascii=False, indent=2)
        f.write('\n')
print(f'lang: {len(out)} namespaces, {nkeys} keys, still missing {missing_total}')

# ---------------- Patchouli guidebooks ----------------
import patchouli_tool
if os.path.isdir(f'{W}/books_eff'):
    bfiles = sorted(glob.glob(f'{W}/out/b*/*.json'))
    patchouli_tool.apply(f'{W}/books_eff', bfiles, rp)

# ---------------- quests ----------------
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import quests_tool as qt
QD = f'{W}/ws/overrides/config/ftbquests/quests'
qunits = json.load(open(f'{W}/quest_units.json'))
by_file = collections.defaultdict(dict)
for uid, en in qunits.items():
    rel, line, kind = uid.split('#')
    ja = tr.get(uid)
    if ja is None:
        issues['quest_missing'] += 1
        continue
    ja = fix_json_wrap(en, ja)
    by_file[rel][int(line)] = (kind, en, ja)
for dst_root in (f'{R}/overrides/config/ftbquests/quests', f'{R}/overrides/config/config/ftbquests/quests'):
    if os.path.isdir(dst_root):
        shutil.rmtree(dst_root)
    for root, _, files in os.walk(QD):
        for fn in files:
            src = os.path.join(root, fn)
            rel = os.path.relpath(src, QD)
            text = open(src, encoding='utf-8').read()
            text = qt.apply(text, by_file.get(rel, {}))
            dst = os.path.join(dst_root, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            open(dst, 'w', encoding='utf-8').write(text)
print('quests written; issues:', dict(issues))
