import json, re, difflib
lines=[l.strip() for l in open('script.txt',encoding='utf-8') if l.strip()]
# tokens: keep ':' '?' etc attached; drop standalone punctuation tokens by merging to previous word
SW=[]
for li,l in enumerate(lines):
    toks=l.split(' ')
    for t in toks:
        if not t: continue
        if re.fullmatch(r"[:;?!»«…]+",t):
            if t=='«': SW.append(['«',li]); continue
            SW[-1][0]+= (' '+t); continue
        if SW and SW[-1][0]=='«' and SW[-1][1]==li: SW[-1][0]='« '+t; continue
        SW.append([t,li])
def norm(w):
    w=w.lower().replace('’',"'")
    return re.sub(r"[^a-zàâäéèêëîïôöùûüçœ]",'',w)
d=json.load(open('align_words.json'))['chunks']
# dedupe ASR chunk overlaps (time going backwards)
C=[];mx=-1
for c in d:
    s,e=c['timestamp']
    if e is None: e=s+.3
    if s < mx-0.3: continue
    C.append([c['text'].strip(),s,e]); mx=max(mx,e)
a=[norm(w) for w,_ in SW]; b=[norm(c[0]) for c in C]
sm=difflib.SequenceMatcher(a=a,b=b,autojunk=False)
T=[None]*len(SW)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal':
        for k in range(i2-i1): T[i1+k]=C[j1+k][1:3]
    elif tag=='replace':
        n,m=i2-i1,j2-j1
        # spread the span
        s0,e0=C[j1][1],C[j2-1][2]
        for k in range(n): T[i1+k]=[s0+(e0-s0)*k/n, s0+(e0-s0)*(k+1)/n]
known=[i for i,t in enumerate(T) if t]
for i in range(len(T)):
    if T[i]: continue
    p=max([k for k in known if k<i],default=None); n=min([k for k in known if k>i],default=None)
    t0=T[p][1] if p is not None else 0; t1=T[n][0] if n is not None else t0+.3
    cnt=(n-p) if (p is not None and n is not None) else 2
    f0=(i-(p if p is not None else i-1))/cnt; f1=f0+1/cnt
    T[i]=[t0+(t1-t0)*f0, t0+(t1-t0)*f1]
# monotonic fix
for i in range(1,len(T)):
    if T[i][0]<T[i-1][0]: T[i][0]=T[i-1][1]
    if T[i][1]<T[i][0]: T[i][1]=T[i][0]+.05
# --- recalage sur les silences réels (25/12/2026) : chaque ponctuation est appariée à un silence, les mots sont étirés entre ces ancres ---
import subprocess
log=subprocess.run(['ffmpeg','-i','voix_t.wav','-af','silencedetect=noise=-38dB:d=0.16','-f','null','-'],capture_output=True,text=True).stderr
VL=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','voix_t.wav']))
S0=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',log)];E0=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',log)]
if len(E0)<len(S0):E0.append(VL)
SL=[(a,b) for a,b in zip(S0,E0) if a>.1 and b<VL-.1]
vs=[b for a,b in zip(S0,E0) if a<=.1]; VS=vs[0] if vs else 0.; ve=[a for a,b in zip(S0,E0) if b>=VL-.1]; VE=ve[0] if ve else VL
BD=[i for i in range(len(SW)-1) if re.search(r'[.?!…»:,;]$',SW[i][0]) or SW[i+1][0].startswith('«')]
g=[(min(T[i][1],T[i+1][0])+max(T[i][1],T[i+1][0]))/2 for i in BD]
strong=[bool(re.search(r'[.?!…:»]$',SW[i][0])) for i in BD]
# programmation dynamique : durée de parole entre deux silences comparée à la longueur du texte (indépendant de Whisper), + petit terme Whisper
import math
n,m=len(BD),len(SL)
W_=[len(norm(w))+1.5 for w,_ in SW]; CW=[0]
for x in W_: CW.append(CW[-1]+x)
def spk(a,b,ja,jb): return max(.03,(b-a)-sum(SL[k][1]-SL[k][0] for k in range(ja,jb)))   # parole hors silences internes
RATE=CW[-1]/spk(VS,VE,0,m)
def seg_cost(c,d,skip,sk):   # c caractères, d secondes, silences internes ignorés, ponctuations sans silence
    return 2.2*abs(math.log(d*RATE/max(c,1)))*min(1.6,(c/14)**.5)+sum(min(2.5,3.*x) for x in skip)+sum(1.6 if x else .35 for x in sk)
best={(-1,-1):(0,None)}
nodes=[(-1,-1)]
for i in range(n):
    for j in range(m):
        gg=min(abs(g[i]-SL[j][0]),abs(g[i]-SL[j][1])) if not SL[j][0]<=g[i]<=SL[j][1] else 0
        bc=None
        for (pi,pj) in nodes:
            if pi>=i or pj>=j or i-pi>6 or j-pj>6: continue
            t0=SL[pj][1] if pj>=0 else VS; w0=BD[pi]+1 if pi>=0 else 0
            c=best[(pi,pj)][0]+seg_cost(CW[BD[i]+1]-CW[w0],spk(t0,SL[j][0],pj+1,j),[SL[k][1]-SL[k][0] for k in range(pj+1,j)],[strong[k] for k in range(pi+1,i)])+min(.6,.15*gg)
            if bc is None or c<bc[0]: bc=(c,(pi,pj))
        if bc: best[(i,j)]=bc; nodes.append((i,j))
end=None
for (pi,pj) in nodes:
    t0=SL[pj][1] if pj>=0 else VS; w0=BD[pi]+1 if pi>=0 else 0
    c=best[(pi,pj)][0]+seg_cost(CW[-1]-CW[w0],spk(t0,VE,pj+1,m),[SL[k][1]-SL[k][0] for k in range(pj+1,m)],[strong[k] for k in range(pi+1,n)])
    if end is None or c<end[0]: end=(c,(pi,pj))
MT=[];p=end[1]
while p!=(-1,-1): MT.append((BD[p[0]],SL[p[1]]));p=best[p][1]
MT.sort();mis=[SW[BD[i]][0] for i in range(n) if strong[i] and BD[i] not in {x for x,_ in MT}]
print('ancres',len(MT),'/',n,'silences',m,'sans silence :',mis)
seg=[];st=0;t0=VS
for i,(a,b) in MT: seg.append((st,i,t0,a));st=i+1;t0=b
seg.append((st,len(SW)-1,t0,VE)); big=0
for a,b,x,y in seg:
    u,v=T[a][0],max(T[b][1],T[a][0]+.05)
    dur=[max(.05,T[k+1][0]-T[k][0]) if k<b else max(.1,T[k][1]-T[k][0]) for k in range(a,b+1)]
    ln=[len(norm(SW[k][0]))+1.2 for k in range(a,b+1)]
    # mélange : temps mesurés s'ils sont cohérents, sinon longueur des mots
    r=(y-x)/(v-u); al=.35 if .85<r<1.18 else 0.
    if not al: big+=1
    dd=[al*d/sum(dur)+(1-al)*l/sum(ln) for d,l in zip(dur,ln)]; p=x
    for k,d in zip(range(a,b+1),dd): T[k]=[p,p+d*(y-x)];p+=d*(y-x)
print('segments recalés sur la longueur des mots :',big,'/',len(seg))
out=[]
for (w,li),t in zip(SW,T):
    while len(out)<=li: out.append([])
    out[li].append([w,round(t[0],3),round(t[1],3)])
json.dump(out,open('align_lines.json','w'),ensure_ascii=False)
for li,L in enumerate(out): print(li, L[0][1], L[-1][2], ' '.join(x[0] for x in L)[:70])
