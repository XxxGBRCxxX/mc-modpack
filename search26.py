import json,ssl,urllib.request,urllib.parse
CTX=ssl.create_default_context(); CTX.check_hostname=False; CTX.verify_mode=ssl.CERT_NONE
UA={"User-Agent":"xplus-check/1.0"}
def api(path,params=None):
    u="https://api.modrinth.com/v2/"+path
    if params: u+="?"+urllib.parse.urlencode(params)
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=45,context=CTX))
for q in ["backup","anti xray","economy shop","claim protection","anticheat","whitelist login","scoreboard","quest","tpa","land claim"]:
    try:
        r=api("search",{"query":q,"facets":'[["versions:26.1.2"],["categories:fabric"],["project_type:mod"]]',"limit":6})
        print(f"\n## {q}  (hits {r['total_hits']})")
        for h in r["hits"][:6]:
            print(f"   {h['slug']:<28} {h['title'][:34]:<36} dl={h['downloads']:<9} ss={h.get('server_side')}")
    except Exception as e:
        print(q,"ERR",e)
