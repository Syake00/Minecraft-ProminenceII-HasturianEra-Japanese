#!/usr/bin/env python3
"""Usage: python3 validate.py chunks/XXX.json out/XXX/   -> reports missing keys & format problems."""
import json,sys,os,re,collections
chunk=json.load(open(sys.argv[1]))['units']; od=sys.argv[2]
out={}
for f in sorted(os.listdir(od)) if os.path.isdir(od) else []:
    if f.endswith('.json'):
        try: out.update(json.load(open(os.path.join(od,f))))
        except Exception as e: print('INVALID JSON FILE',f,e)
PH=re.compile(r'%(?:\d+\$)?[-#+0,(]*\d*(?:\.\d+)?[sdfxXcboegh%]|\{[A-Za-z0-9_.:-]*\}|\$\([^)]*\)|%n%')
FC=re.compile(r'[§&][0-9a-fk-orA-FK-OR]')
probs=collections.Counter(); miss=[]
for u,en in chunk.items():
    if u not in out: miss.append(u); continue
    ja=out[u]
    if not isinstance(ja,str): print('NOT STRING',u); continue
    def norm(lst): return sorted(re.sub(r'%(\d+)\$','%',x) for x in lst)
    pe,pj=norm(PH.findall(en)),norm(PH.findall(ja))
    if pe!=pj: print(f'PLACEHOLDER {u}\n  en={en[:200]!r}\n  ja={ja[:200]!r}'); probs['ph']+=1
    if sorted(x.lower() for x in FC.findall(en))!=sorted(x.lower() for x in FC.findall(ja)) and '&' not in en.replace('&','',0)[:0]:
        if len(FC.findall(en))!=len(FC.findall(ja)): print(f'FORMATCODE-COUNT {u}\n  en={en[:200]!r}\n  ja={ja[:200]!r}'); probs['fc']+=1
    if en.count('\n')!=ja.count('\n'): print(f'NEWLINE {u}'); probs['nl']+=1
    s=en.strip()
    en_is_json=False
    try: json.loads(s); en_is_json=s[:1] in '[{'
    except Exception: pass
    if en_is_json:
        try: json.loads(ja)
        except Exception: print(f'JSONCOMPONENT-BROKEN {u}: {ja[:200]!r}'); probs['json']+=1
    if re.search(r'[A-Za-z]{4,}',en) and not re.search(r'[ぁ-んァ-ヶ一-龠ー]',ja) and ja==en:
        probs['untranslated?']+=1
extra=[u for u in out if u not in chunk]
print(f'units={len(chunk)} translated={len(chunk)-len(miss)} missing={len(miss)} extra={len(extra)} problems={dict(probs)}')
if miss: print('MISSING (first 20):',miss[:20])
