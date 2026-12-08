import json, ssl, urllib.request, urllib.parse, sys
CTX=ssl.create_default_context(); CTX.check_hostname=False; CTX.verify_mode=ssl.CERT_NONE
UA={"User-Agent":"mc-setup/1.0"}
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40,context=CTX))
for q in sys.argv[1:]:
    facets = json.dumps([["versions:26.1.2"],["categories:fabric"]])
    url = "https://api.modrinth.com/v2/search?" + urllib.parse.urlencode({"query":q,"facets":facets,"limit":8})
    d = get(url)
    print("### ", q, " hits:", d["total_hits"])
    for h in d["hits"]:
        print(f"  {h['slug']:<42} {h['title'][:34]:<36} dl={h['downloads']:<9} {h['description'][:60]}")
