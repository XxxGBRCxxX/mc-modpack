import json, os, ssl, sys, urllib.request, urllib.parse, hashlib
from concurrent.futures import ThreadPoolExecutor
CTX=ssl.create_default_context(); CTX.check_hostname=False; CTX.verify_mode=ssl.CERT_NONE
UA={"User-Agent":"mc-setup/1.0"}
OUT = r"./mods-src\server-pack\mods"
os.makedirs(OUT, exist_ok=True)
GV="26.1.2"
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60,context=CTX))

def pick(slug):
    q=urllib.parse.urlencode({"game_versions":json.dumps([GV]),"loaders":json.dumps(["fabric"])})
    vs=get(f"https://api.modrinth.com/v2/project/{slug}/version?{q}")
    if not vs: return None
    rel=[v for v in vs if v["version_type"]=="release"]
    vs.sort(key=lambda v:v["date_published"],reverse=True)
    return (rel[0] if rel else vs[0])

seen=set(); picks={}
def visit(slug, depth=0):
    if slug in seen or depth>3: return
    seen.add(slug)
    v=pick(slug)
    if not v:
        print(f"  !! {slug}: no 26.1.2 fabric build"); return
    picks[slug]=v
    for d in v.get("dependencies",[]):
        if d.get("dependency_type")!="required": continue
        pid=d.get("project_id")
        if not pid: continue
        try:
            p=get(f"https://api.modrinth.com/v2/project/{pid}")
            visit(p["slug"], depth+1)
        except Exception as e:
            print("  dep err",pid,e)

for s in sys.argv[1:]: visit(s)
print(f"resolved {len(picks)} projects")
jobs=[]
for slug,v in picks.items():
    f=v["files"][0]
    proj=get(f"https://api.modrinth.com/v2/project/{slug}")
    print(f"  {slug:<28} {v['version_number'][:26]:<28} side(c/s)={proj['client_side'][:3]}/{proj['server_side'][:3]} {round(f['size']/1048576,2)}MB")
    jobs.append((f["url"], os.path.join(OUT, f["filename"]), f["hashes"]["sha1"], f["size"]))
def dl(j):
    url,path,sha1,size=j
    if os.path.exists(path) and os.path.getsize(path)==size: return "skip"
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=180,context=CTX) as r, open(path+".tmp","wb") as fo:
            while True:
                b=r.read(262144)
                if not b: break
                fo.write(b)
        os.replace(path+".tmp",path); return "ok"
    except Exception as e: return "ERR "+str(e)[:60]
with ThreadPoolExecutor(max_workers=8) as ex:
    for r in ex.map(dl, jobs):
        if r.startswith("ERR"): print(" ",r)
print("mods in", OUT, len(os.listdir(OUT)))
