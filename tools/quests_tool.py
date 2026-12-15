#!/usr/bin/env python3
"""Extract / re-insert translatable strings of FTB Quests .snbt files (line based).
extract: python3 quests_tool.py extract <quests dir> <out.json>"""
import re, json, os, sys
KEYLINE = re.compile(r'^(\s*)(title|subtitle|lock_message): "((?:[^"\\]|\\.)*)"(\s*)$')
STRLINE = re.compile(r'^(\s*)"((?:[^"\\]|\\.)*)"(\s*)$')
HOVER1 = re.compile(r'^(\s*(?:hover|description|subtitle|title): \[")((?:[^"\\]|\\.)*)("\]\s*)$')
GROUP = re.compile(r'^(\s*\{ id: "[0-9A-F]+", title: ")((?:[^"\\]|\\.)*)(" \}\s*)$')
NAME = re.compile(r'(Name: ")((?:[^"\\]|\\.)*)(")')
def unesc(s): return re.sub(r'\\(.)', r'\1', s)
def esc(s): return s.replace('\\', '\\\\').replace('"', '\\"')
def skip(t):
    t2 = t.strip()
    return (not t2) or t2 == '{@pagebreak}' or t2.startswith('{image:') or not re.search(r'[A-Za-z]', re.sub(r'&[0-9a-fk-or]', '', t2))
def scan(text):
    units = []; inarr = False
    for i, line in enumerate(text.split('\n')):
        if re.match(r'^\s*(description|hover): \[\s*$', line): inarr = True; continue
        if inarr and re.match(r'^\s*\]\s*$', line): inarr = False; continue
        m = KEYLINE.match(line)
        if m:
            t = unesc(m.group(3))
            if not skip(t): units.append((i, 'kv', t))
            continue
        if inarr:
            m = STRLINE.match(line)
            if m:
                t = unesc(m.group(2))
                if not skip(t): units.append((i, 'arr', t))
            continue
        m = HOVER1.match(line)
        if m: units.append((i, 'hover1', unesc(m.group(2))))
        m = GROUP.match(line)
        if m: units.append((i, 'group', unesc(m.group(2))))
        for m in NAME.finditer(line):
            try:
                j = json.loads(unesc(m.group(2)))
                if isinstance(j, dict) and 'text' in j: units.append((i, 'name', j['text']))
            except Exception: pass
    return units
def apply(text, tr):
    """tr: {line_no: (kind, en, ja)}"""
    lines = text.split('\n')
    for i, (kind, en, ja) in tr.items():
        line = lines[i]
        if kind == 'kv':
            m = KEYLINE.match(line); assert m and unesc(m.group(3)) == en, (i, line)
            lines[i] = f'{m.group(1)}{m.group(2)}: "{esc(ja)}"{m.group(4)}'
        elif kind == 'arr':
            m = STRLINE.match(line); assert m and unesc(m.group(2)) == en, (i, line)
            lines[i] = f'{m.group(1)}"{esc(ja)}"{m.group(3)}'
        elif kind == 'hover1':
            m = HOVER1.match(line); assert m and unesc(m.group(2)) == en, (i, line)
            lines[i] = f'{m.group(1)}{esc(ja)}{m.group(3)}'
        elif kind == 'group':
            m = GROUP.match(line); assert m and unesc(m.group(2)) == en, (i, line)
            lines[i] = f'{m.group(1)}{esc(ja)}{m.group(3)}'
        elif kind == 'name':
            def rep(m):
                j = json.loads(unesc(m.group(2)))
                if j.get('text') == en:
                    j['text'] = ja
                    return m.group(1) + esc(json.dumps(j, ensure_ascii=False, separators=(',', ':'))) + m.group(3)
                return m.group(0)
            lines[i] = NAME.sub(rep, line)
    return '\n'.join(lines)
if __name__ == '__main__' and sys.argv[1] == 'extract':
    qd = sys.argv[2]; out = {}
    for root, _, fs in os.walk(qd):
        for f in sorted(fs):
            p = os.path.join(root, f); rel = os.path.relpath(p, qd)
            for i, kind, t in scan(open(p, encoding='utf-8').read()): out[f'{rel}#{i}#{kind}'] = t
    json.dump(out, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0)
    print(len(out), 'units')
