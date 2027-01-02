import json,math,re,pathlib
H,G,riv,st=json.load(open('/tmp/w/x.json'))
j=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
D=dict(G)
W=[c for c in D['강서구'] if c[0]>37.5728 and c[1]>126.8030]; W=sorted(W,key=lambda c:c[1])
E=[c for c in D['강동구'] if c[0]>37.557 and c[1]<127.1792 and c[1]>127.1152 and c[0]>37.557][:9]; E=sorted([c for c in E if c[1]<=127.1668],key=lambda c:c[1])
mid=[c for c in riv if 126.8605<=c[1]<127.1150]
river=W+[[37.5718,126.8598]]+mid+[[37.5505,127.116],[37.5575,127.1152]]+E
C={'1호선':'#0052A4','2호선':'#00A84D','3호선':'#EF7C1C','4호선':'#00A5DE','5호선':'#996CAC','6호선':'#CD7C2F','7호선':'#747F00','8호선':'#E6186C','9호선':'#BDB092','수인분당선':'#FABE00','신분당선':'#D4003B','신림선':'#6789CA','공항철도':'#0090D2','경의중앙선':'#77C4A3','우이신설선':'#A5B33C','경춘선':'#0C8E72','서해선':'#81A914','김포골드라인':'#A17800'}
CH={'공항철도':[['A01','A02','A03','A04','A042','A05']],'경의중앙선':[['K110','K826','K312'],['P313','P312','K315']]}
L=[];S={};SL={}
for l,c in C.items():
    m={f:(n,y,x) for n,f,y,x in st[l]}; seg=[]
    for f in m:
        S[m[f][0]]=m[f][1:]
        if l not in SL.setdefault(m[f][0],[]): SL[m[f][0]].append(l)
        if l=='공항철도': continue
        a=re.match(r'^([A-Z]*)(\d+)(?:-(\d+))?$',f); p,n,b=a[1],int(a[2]),a[3]
        nx=[f'{p}{n}-{int(b)+1}'] if b else [f'{p}{n+1}']+([f'{f}-1'] if f'{f}-1' in m else [])
        if f=='243':nx=['201']
        if f=='141' and l=='1호선':nx.append('P142')
        if f=='548':nx.append('P549')
        for t in nx:
            if t in m:
                d=math.hypot((m[f][1]-m[t][1])*111,(m[f][2]-m[t][2])*88)
                if d<6: seg.append([m[f][1:],m[t][1:]])
                else: print('skip',l,f,t,round(d,1))
    for ch in CH.get(l,[]): seg+=[[m[a][1:],m[b][1:]] for a,b in zip(ch,ch[1:])]
    L.append([c,seg])
t=open('/tmp/w/t.html').read()
for k,v in dict(Z=json.load(open('/tmp/w/z.json')),R=river,L=L,S=[[n,*c,SL[n]] for n,c in S.items()],C=C).items(): t=t.replace(f'/*{k}*/',j(v))
t=t.replace('/*H*/','[\n'+',\n'.join(map(j,H))+'\n]').replace('/*G*/','[\n'+',\n'.join(map(j,G))+'\n]')
out=pathlib.Path('/mnt/project-files/wedding-hall-map/');out.mkdir(exist_ok=True)
(out/'index.html').write_text(t); print(len(t))
t=t.replace('https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css','/tmp/lf/package/dist/leaflet.css').replace('https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js','/tmp/lf/package/dist/leaflet.js').replace('<link rel="stylesheet" href="https://cdn.jsdelivr','<link data-x="')
open('/tmp/w/test.html','w').write(t)
