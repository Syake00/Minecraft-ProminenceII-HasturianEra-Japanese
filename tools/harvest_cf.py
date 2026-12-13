import json,os,urllib.request,zipfile,io,re,collections,concurrent.futures as cf,sys,urllib.parse
W='/tmp/claude-0/s/267796943274/scratchpad/work'
M=json.load(open(f'{W}/merged.json')); en,ja=M['en'],M['ja']
harv=json.load(open(f'{W}/harvest_mr.json'))
recs=json.load(open(f'{W}/lang/_index.json'))
missing={ns:{k for k in en[ns] if k not in ja.get(ns,{}) and en[ns][k].strip() and k not in harv.get(ns,{})} for ns in en}
jar_ns=collections.defaultdict(set)
for r in recs:
    if r['lang']=='en_us' and missing.get(r['ns']): jar_ns[r['origin'].split('/')[0]].add(r['ns'])
mm=json.load(open(f'{W}/modrinth_map.json'))
UA={'User-Agent':'jp-translation-tool/1.0'}
def get(url): return urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=180).read()
targets=[j for j in jar_ns if j not in mm or len(sys.argv)>1]
def proc(jar):
    pid=jar.split('__')[0]
    try: info=json.loads(get(f'https://api.cfwidget.com/{pid}'))
    except Exception as e: return jar,[],'cfw '+str(e)
    files=sorted(info.get('files',[]),key=lambda f:f.get('id',0),reverse=True)
    cands=[]
    def pick(f):
        for x in files:
            if f(x) and x not in cands: cands.append(x); return
    vs=lambda x:[v.lower() for v in x.get('versions',[])]
    pick(lambda x:'1.20.1' in vs(x) and 'fabric' in vs(x))
    pick(lambda x:'1.20.1' in vs(x))
    pick(lambda x:True)
    out=[]
    for x in cands:
        fid=x['id']; name=x['name']
        url=f"https://mediafilez.forgecdn.net/files/{fid//1000}/{fid%1000:03d}/{urllib.parse.quote(name)}"
        try: data=get(url)
        except Exception as e:
            try:
                loc=urllib.request.urlopen(urllib.request.Request(f'https://www.curseforge.com/api/v1/mods/{pid}/files/{fid}/download',headers=UA),timeout=60).geturl()
                data=get(loc.split('?')[0].replace('edge.forgecdn.net','mediafilez.forgecdn.net'))
            except Exception as e2: continue
        res={}
        def walk(z,depth=0):
            for n in z.namelist():
                m=re.match(r'^assets/([^/]+)/lang/(en_us|ja_jp)\.json$',n)
                if m:
                    try: res.setdefault(m.group(1),{})[m.group(2)]=json.loads(re.sub(r',(\s*[}\]])',r'\1',z.read(n).decode('utf-8-sig')))
                    except Exception: pass
                elif n.endswith('.jar') and depth<2:
                    try: walk(zipfile.ZipFile(io.BytesIO(z.read(n))),depth+1)
                    except Exception: pass
        try: walk(zipfile.ZipFile(io.BytesIO(data)))
        except Exception: continue
        out.append((name,res))
    return jar,out,None
h2=collections.defaultdict(dict); hints=json.load(open(f'{W}/hints_mr.json'))
with cf.ThreadPoolExecutor(10) as ex:
    for jar,out,err in ex.map(proc,targets):
        if err: print('ERR',jar,err)
        n=0
        for vn,res in out:
            for ns,d in res.items():
                if ns not in missing or 'ja_jp' not in d: continue
                newen=d.get('en_us',{})
                for k,v in d['ja_jp'].items():
                    if k in missing[ns] and isinstance(v,str) and k not in h2[ns]:
                        if newen.get(k)==en[ns][k]: h2[ns][k]=v; n+=1
                        else: hints.setdefault(ns,{}).setdefault(k,{'ja':v,'en_then':newen.get(k)})
        if n: print(jar,n)
for ns,d in h2.items(): harv.setdefault(ns,{}).update(d)
json.dump(harv,open(f'{W}/harvest_mr.json','w'),ensure_ascii=False,indent=0)
json.dump(hints,open(f'{W}/hints_mr.json','w'),ensure_ascii=False,indent=0)
print('cf harvested',sum(len(v) for v in h2.values()),'total',sum(len(v) for v in harv.values()))
