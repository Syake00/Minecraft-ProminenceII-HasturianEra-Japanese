import json, os, re, sys, collections
W='/tmp/claude-0/s/267796943274/scratchpad/work'
recs=json.load(open(f'{W}/lang/_index.json'))+json.load(open(f'{W}/lang_packs/_index.json'))
def load(rec):
    raw=open(rec['file'],'rb').read().decode('utf-8-sig',errors='replace')
    if rec['ext']=='lang':
        d={}
        for line in raw.splitlines():
            if '=' in line and not line.strip().startswith('#'):
                k,v=line.split('=',1); d[k.strip()]=v
        return d
    try:
        return json.loads(raw)
    except Exception:
        # strip comments / trailing commas
        s=re.sub(r'^\s*//.*$','',raw,flags=re.M)
        s=re.sub(r',(\s*[}\]])',r'\1',s)
        try: return json.loads(s)
        except Exception as e:
            print('PARSEFAIL',rec['file'],e,file=sys.stderr); return {}
opts=open(f'{W}/ws/overrides/config/yosbr/options.txt').read()
rp=json.loads(re.search(r'^resourcePacks:(.*)$',opts,re.M).group(1))
jarnames={f.split('__',1)[1]:f for f in os.listdir(f'{W}/jars')}
order=[]  # list of (origin, prefix)
for p in rp:
    if p.startswith('file/'):
        n=p[5:]
        if n in jarnames: order.append((jarnames[n],''))
        elif os.path.exists(f'{W}/packs/paxi-resources__{n}'): pass
        else:
            cand=[o for o in os.listdir(f'{W}/packs') if o.endswith('__'+n)]
            if cand: order.append((cand[0],''))
    elif p=='prominent:archon': order.append(('Prominent-GLOBAL-MC1.20.1-4.1.12.jar','resourcepacks/archon'))
    elif p=='prominent:magic_resistance_name': order.append(('Prominent-GLOBAL-MC1.20.1-4.1.12.jar','resourcepacks/magic_resistance_name'))
    elif p.endswith('.zip'):
        order.append(('paxi-resourcepacks__'+p,''))
# Paxi loads every pack in config/paxi/resourcepacks regardless of options.txt: append the ones not listed
for f in sorted(os.listdir(f'{W}/ws/overrides/config/paxi/resourcepacks')):
    key=('paxi-resourcepacks__'+f,'')
    if key not in order: order.append(key)
packset={o for o in order}
modlevel=[r for r in recs if not r['prefix'] and (r['origin'].split('/')[0],'') not in packset and not r['origin'].startswith('paxi-')]
packlevel=collections.defaultdict(list)
for r in recs:
    key=(r['origin'].split('/')[0], r['prefix'])
    if key in packset and r['origin'].count('/')==0: packlevel[key].append(r)
en=collections.defaultdict(dict); ja=collections.defaultdict(dict); src=collections.defaultdict(dict)
modeen=collections.defaultdict(dict)
for r in modlevel:
    d=load(r)
    if r['lang']=='en_us':
        for k,v in d.items():
            if isinstance(v,str): en[r['ns']][k]=v; src[r['ns']][k]=r['origin']; modeen[r['ns']][k]=v
    else:
        for k,v in d.items():
            if isinstance(v,str): ja[r['ns']][k]=v
overridden=collections.defaultdict(dict)
for key in order:
    for r in packlevel.get(key,[]):
        d=load(r)
        tgt = en if r['lang']=='en_us' else ja
        for k,v in d.items():
            if not isinstance(v,str): continue
            if r['lang']=='en_us' and k in en[r['ns']] and en[r['ns']][k]!=v: overridden[r['ns']][k]=key[0]
            if r['lang']=='en_us': src[r['ns']][k]=key[0]
            tgt[r['ns']][k]=v
van_ja=json.load(open(f'{W}/vanilla/ja_jp.json')); van_en=json.load(open(f'{W}/vanilla/en_us.json'))
for k,v in van_ja.items(): ja['minecraft'].setdefault(k,v)
json.dump({'en':en,'ja':ja,'src':src,'overridden':overridden,'modeen':modeen},open(f'{W}/merged.json','w'),ensure_ascii=False)
tot=0; rows=[]
for ns in en:
    miss=[k for k in en[ns] if k not in ja[ns] and en[ns][k].strip()]
    # stale: pack override where ja exists from mod but en changed
    stale=[k for k in overridden[ns] if k in ja[ns] and not (ns=='minecraft' and False)]
    words=sum(len(en[ns][k].split()) for k in miss)
    if miss or stale: rows.append((words,len(miss),len(stale),len(en[ns]),ns))
    tot+=len(miss)
rows.sort(reverse=True)
print('namespaces',len(en),'missing keys',tot,'missing words',sum(r[0] for r in rows),'stale',sum(r[2] for r in rows))
for r in rows: print(*r)
