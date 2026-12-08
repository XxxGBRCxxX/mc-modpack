import json, os, ssl, urllib.request, hashlib
from concurrent.futures import ThreadPoolExecutor
CTX=ssl.create_default_context(); CTX.check_hostname=False; CTX.verify_mode=ssl.CERT_NONE
UA={"User-Agent":"mc-setup/1.0"}
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=90,context=CTX))
DEST=r"./mods-src\jre25"
man=get("https://piston-meta.mojang.com/v1/packages/d441e0e6d05f3cb87d3c522fa257734ea3c4260c/manifest.json")
files=man["files"]
print("entries",len(files))
jobs=[]
for path,info in files.items():
    dst=os.path.join(DEST,*path.split("/"))
    if info["type"]=="directory":
        os.makedirs(dst,exist_ok=True); continue
    if info["type"]!="file": continue
    dl=info["downloads"]["raw"]
    jobs.append((dl["url"],dst,dl["sha1"]))
print("files to fetch",len(jobs))
def one(j):
    url,dst,sha=j
    os.makedirs(os.path.dirname(dst),exist_ok=True)
    if os.path.exists(dst):
        return "skip"
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=120,context=CTX) as r, open(dst+".tmp","wb") as f:
            f.write(r.read())
        os.replace(dst+".tmp",dst)
        return "ok"
    except Exception as e:
        return "ERR "+str(e)[:50]
errs=[]
with ThreadPoolExecutor(max_workers=16) as ex:
    for r in ex.map(one,jobs):
        if r.startswith("ERR"): errs.append(r)
print("errors",len(errs),errs[:3])
exe=os.path.join(DEST,"bin","java.exe")
print("java.exe exists",os.path.exists(exe))
