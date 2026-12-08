import json, ssl, urllib.request, urllib.parse, sys
CTX=ssl.create_default_context(); CTX.check_hostname=False; CTX.verify_mode=ssl.CERT_NONE
UA={"User-Agent":"mc-setup/1.0"}
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40,context=CTX))
q = urllib.parse.urlencode({"game_versions":json.dumps(["26.1.2"]),"loaders":json.dumps(["fabric"])})
for slug in sys.argv[1:]:
    try:
        d = get(f"https://api.modrinth.com/v2/project/{slug}/version?{q}")
    except Exception as e:
        print(f"{slug:<32} -- not found / {str(e)[:40]}"); continue
    if not d:
        print(f"{slug:<32} -- no 26.1.2 fabric build"); continue
    d.sort(key=lambda v: v["date_published"], reverse=True)
    for v in d[:2]:
        f=v["files"][0]
        print(f"{slug:<32} {v['version_number'][:28]:<30} {v['version_type']:<7} {round(f['size']/1048576,2):>6}MB  {f['filename'][:60]}")
