import json,glob,re,collections,sys
W='/tmp/claude-0/s/267796943274/scratchpad/work'
M=json.load(open(f'{W}/merged.json')); EN,JA=M['en'],M['ja']
harv=json.load(open(f'{W}/harvest_mr.json'))
tr={}
for f in sorted(glob.glob(f'{W}/out/*/*.json')): tr.update(json.load(open(f)))
van_ja=json.load(open(f'{W}/vanilla/ja_jp.json')); van_en=json.load(open(f'{W}/vanilla/en_us.json'))
def jaof(ns,k):
    return tr.get(f'{ns}|{k}') or harv.get(ns,{}).get(k) or JA.get(ns,{}).get(k)
names=collections.defaultdict(collections.Counter)
CAT=re.compile(r'^(item|block|entity|effect|enchantment|biome|structure)\.')
for ns,d in EN.items():
    for k,v in d.items():
        if not CAT.match(k) or '.desc' in k or 'tooltip' in k or k.count('.')>2: continue
        v2=re.sub(r'§.','',v).strip()
        if not v2 or len(v2.split())>5 or not v2[0].isupper(): continue
        j=jaof(ns,k)
        if j and re.search('[ぁ-んァ-ヶ一-龠]',j): names[v2][re.sub(r'§.','',j)]+=1
canon={e:c.most_common(1)[0][0] for e,c in names.items()}
# only distinctive: multiword or single word >=6 letters
common=set(w.strip() for w in open(f'{W}/common_words.txt').read().split()) if False else set()
terms=sorted([e for e in canon if (len(e.split())>=2 or (len(e)>=6 and e not in ('Diamond','Copper','Silver','Bamboo','Cobweb'))) and re.match(r"^[A-Z][A-Za-z' -]+$",e)],key=len,reverse=True)
pat=re.compile(r'\b(' + '|'.join(re.escape(t) for t in terms) + r')\b')
targets=json.load(open(f'{W}/quest_units.json'))
for c in glob.glob(f'{W}/chunks/s*.json'): targets.update(json.load(open(c))['units'])
flags=[]
for uid,en in targets.items():
    ja=tr.get(uid)
    if not ja: continue
    en2=re.sub(r'[&§][0-9a-fk-or]','',en)
    found=set(m.group(1) for m in pat.finditer(en2))
    for t in found:
        exp=canon[t]
        if exp not in re.sub(r'[&§][0-9a-fk-or]','',ja):
            flags.append({'uid':uid,'term':t,'expected':exp,'ja':ja})
json.dump(flags,open(f'{W}/consistency_flags.json','w'),ensure_ascii=False,indent=1)
c=collections.Counter(f['term'] for f in flags)
print(len(flags),'flags',len(c),'terms'); print(c.most_common(50))
