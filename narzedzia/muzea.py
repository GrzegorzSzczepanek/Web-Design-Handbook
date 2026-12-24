# Dzieła z domeny publicznej ze zbiorów The Met do praw/m-*.jpg
import os;os.makedirs("praw",exist_ok=True)
import urllib.request,json
def g(u):return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 handbook'}),timeout=30).read()
for n,i in [('m-secesja',637486),('m-popova',753996),('m-kanbara',36937),('m-shono',36521),('m-talerz',21284),('m-misa',191973),('m-talerz2',6046)]:
    x=json.loads(g(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}'));open(f'praw/{n}.jpg','wb').write(g(x['primaryImage'] or x['primaryImageSmall']));print(n,x['title'],'|',x['artistDisplayName'],x['objectDate'],x['objectURL'],x['isPublicDomain'])
