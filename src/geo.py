import json,re,math
H=[]
K='n gu ad ll ml mh rl rh g c t m k f st d s'.split()
for L in open('/tmp/w/halls.txt'):
    p=L.rstrip('\n').split('|'); assert len(p)==17,(len(p),L)
    o=dict(zip(K,p)); a,b=o.pop('ll').split(','); o['y']=float(a);o['x']=float(b)
    for q in ['ml','mh','rl','rh','g','c','k']: o[q]=int(o[q]) if o[q] else None
    sw='강서구 양천구 영등포구 구로구 금천구 동작구 관악구'.split()
    if o['s']=='grand-conventioncenter': o['k']=2
    H.append(o)
g=json.load(open('/tmp/geo/gu.json'))['features']
R=lambda c:[round(c[1],4),round(c[0],4)]
G=[[f['properties']['name'],[R(c) for c in f['geometry']['coordinates'][0]]] for f in g]
south=set('강남구 서초구 송파구 강동구 동작구 관악구 영등포구 구로구 금천구 양천구 강서구'.split())
D={n:[tuple(c) for c in r] for n,r in G}
N={c for n in D if n not in south for c in D[n]};S={c for n in south for c in D[n]}
riv=sorted(N&S,key=lambda c:c[1])
print(len(riv)); 
for n in ['강서구','강동구']:
    print(n,[c for c in D[n] if (n=='강서구' and c[0]>37.565) or (n=='강동구' and c[0]>37.55)])
d=json.load(open('/tmp/geo/st.json'))['DATA']
lines={}
for s in d:
    if not(37.42<s['lat']<37.70 and 126.77<s['lng']<127.19):continue
    lines.setdefault(s['line'],[]).append(s)
print({l:sorted(x['fr_code'] for x in v) for l,v in lines.items() if l in('1호선','2호선','5호선','경의중앙선','수인분당선')})
X={}
for L in open('/tmp/w/extra.txt'):
    a=L.rstrip('\n').split('|'); assert len(a)==8,L
    X[a[0]]=a[1:]
for s in X: assert any(h['s']==s for h in H),s
B={a[0]:a[1:] for a in (L.rstrip('\n').split('|') for L in open('/tmp/w/bld.txt'))}
for h in H:
    if h['t']=='T': h['b']='H'
    elif h['s'] in B: h['b'],h['bn']=B.pop(h['s'])
    else: h['b']=''
assert not B,B
for h in H:
    if h['s']=='arteswedding': h['src']='https://arteswedding.thewedd.com/';h['nt']='안내 페이지에는 식대 4만8천원, 대관료 460만원으로 나오지만 언제 가격인지 적혀 있지 않아 미공개로 두었어요. 지도 위치는 주소로 추정했어요.'
P={}
for l,v in lines.items():
    for s in v: P[s['name']]=(s['lat'],s['lng'])
km=lambda a,b:math.hypot((a[0]-b[0])*111,(a[1]-b[1])*88.1)
HUB=[['서남권',[['여의도','여의도',1.5],['영등포·당산','영등포구청',2],['신도림·문래','신도림',1.7],['구로디지털·대림','구로디지털단지',2.2],['신림·보라매','신림',2.3],['사당·이수','사당',3.5],['마곡·발산','발산',2.8]]],
['도심·강북',[['서울역·시청','서울',1.5],['광화문·종로','광화문',1.8],['명동·충무로','충무로',1.6],['용산·한남','이태원',3],['공덕·홍대','공덕',3.2],['상암·DMC','디지털미디어시티',2],['성북·노원','미아사거리',6]]],
['강남권',[['강남역·역삼','강남',2.1],['신사·논현','신사',1.7],['삼성·청담','삼성',2],['고속터미널·반포','고속터미널',1.7],['양재·교대','양재',2.5],['수서·문정','문정',2.8],['잠실·송파','잠실',2.5]]],
['동부',[['건대·강변','건대입구',3],['왕십리·성수','왕십리',2.2],['천호·광나루','천호',2.8],['회기·청량리','회기',2]]]]
i=0;Z=[]
for gname,hs in HUB:
    row=[]
    for n,st,r in hs:
        c=P.get(st) or next(P[q] for q in P if q.startswith(st)); row.append([n,round(c[0],4),round(c[1],4),i])
        for h in H:
            if km((h['y'],h['x']),c)<=r: h.setdefault('a',[]).append(i)
        i+=1
    Z.append([gname,row])
for h in H:
    c,n=min((km((h['y'],h['x']),P[q]),q) for q in P); h['w']=round(c*1000,-1);h['w']=int(h['w']);h['ws']=re.sub(r'\(.*','',n).removesuffix('역')+'역'
    if h['s'] in X:
        for k,v in zip(['u','t2','p','pf','i','v','e'],X[h['s']]):
            if v: h[k]=v if k in('u','t2') else float(v) if '.' in v else int(v)
    if 'a' not in h:
        R={r[3]:x[2] for (_,row),(_,hs) in zip(Z,HUB) for r,x in zip(row,hs)}
        b=min((km((h['y'],h['x']),(r[1],r[2]))/R[r[3]],r[3],r[0]) for _,row in Z for r in row);h['a']=[b[1]];print('near',h['n'],b)
from collections import Counter
cnt=Counter(a for h in H for a in h['a']) if all('a' in h for h in H) else {}
print([(n,cnt.get(k)) for _,r in Z for n,_,_,k in r])
json.dump(Z,open('/tmp/w/z.json','w'),ensure_ascii=False)
json.dump([H,G,riv,{l:[[s['name'],s['fr_code'],round(s['lat'],4),round(s['lng'],4)] for s in v] for l,v in lines.items()}],open('/tmp/w/x.json','w'),ensure_ascii=False)
print(len(H),sum(h['ml'] is not None for h in H))
