import json, ssl, urllib.request, urllib.parse, sys
CTX=ssl.create_default_context(); CTX.check_hostname=False; CTX.verify_mode=ssl.CERT_NONE
UA={"User-Agent":"mc-setup/1.0"}
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40,context=CTX))
for q in sys.argv[1:]:
    for loaders in (["datapack"],["fabric"]):
        facets=json.dumps([["versions:26.1.2"],["categories:%s"%loaders[0]]])
        d=get("https://api.modrinth.com/v2/search?"+urllib.parse.urlencode({"query":q,"facets":facets,"limit":6}))
        print(f"### {q} [{loaders[0]}] hits={d['total_hits']}")
        for h in d["hits"]:
            print(f"  {h['slug']:<34} {h['title'][:30]:<32} dl={h['downloads']:<9} {h['description'][:55]}")
