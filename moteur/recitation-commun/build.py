# usage : python3 build.py <cfg.py> <dossier audio> <dossier de sortie> [ID...]  -> voix.wav + index.html + thumb.html par récitation (aucun son ajouté)
import sys,json,os,subprocess,numpy as np,soundfile as sf,shutil
cfg,src,dst=sys.argv[1:4]; only=sys.argv[4:]; H=os.path.dirname(os.path.abspath(__file__)); K=os.path.dirname(os.path.dirname(H)); ns={}; exec(open(cfg,encoding='utf-8').read(),ns); SR=48000
def load(f): 
    b=subprocess.run(['ffmpeg','-v','error','-i',f'{src}/{f}','-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(b,'<f4').reshape(-1,2).copy()
def env(x):
    m=x.mean(1);h=480;n=len(m)//h;r=np.sqrt((m[:n*h].reshape(n,h)**2).mean(1)+1e-12);return np.convolve(r,np.ones(7)/7,'same')
for r in ns['R']:
    if only and not any(r['id'].startswith(o) for o in only): continue
    P=[load(f) for f in r['a']]; off=np.cumsum([0]+[len(p)/SR for p in P]); x=np.concatenate(P); e=env(x)
    def low(t,w=.45):   # creux d'énergie le plus proche : le texte change dans la respiration
        a,b=max(0,int((t-w)*100)),min(len(e),int((t+w)*100)); return (a+int(np.argmin(e[a:b])))/100
    c0,c1=r['c']; c1=c1 or len(x)/SR
    if c0>0: c0=low(c0+.05,.25)
    if r['c'][1]: c1=low(c1,.35)
    y=x[int(c0*SR):int(c1*SR)].copy(); n=int(.04*SR); y[:n]*=np.linspace(0,1,n)[:,None]
    thr=np.abs(y).max()*10**(-42/20); last=np.nonzero(np.abs(y).max(1)>thr)[0][-1]; y=y[:min(len(y),last+int(.35*SR))]; n=int((.45 if r['c'][1] else .25)*SR); y[-n:]*=np.linspace(1,0,n)[:,None]
    seg=[]
    for i,(t,a,f) in enumerate(r['seg']):
        if isinstance(t,tuple): t0=off[t[1]]+(low(off[t[1]]+t[2])-off[t[1]] if len(t)>2 else 0)
        else: t0=0 if i==0 else low(t,.3)
        seg.append([0 if i==0 else round(float(t0-c0),2),a,f])
    L=len(y)/SR; T=round(L+.15,2); O=round(T+2.5,2); DUR=round(O+2.8,2)
    d=f"{dst}/{r['id']}"; os.makedirs(d+'/img',exist_ok=True); shutil.copy(K+'/charte/logo/logo_video_moteur.png',d+'/img/logo.png'); shutil.copy(K+'/charte/grain_papier.png',d+'/img/grain.png')
    if not os.path.exists(d+'/node_modules'): os.symlink('/home/claude/travail/had/node_modules',d+'/node_modules')
    sf.write(d+'/rec.wav',np.concatenate([y,np.zeros((int((DUR-L)*SR),2),np.float32)]),SR,subtype='FLOAT')
    D=dict(id=r['id'],s=r['s'],ref=r['ref'],rec=r['rec'],sar=r['sar'],card=r['card'],titre=r['t'],th=r['th'],seg=seg,TITLE=T,OUT=O,DUR=DUR); J=json.dumps(D,ensure_ascii=False)
    open(d+'/data.json','w').write(J)
    for a,b in (('tpl.html','index.html'),('thumb_tpl.html','thumb.html')): open(f'{d}/{b}','w',encoding='utf-8').write(open(f'{H}/{a}',encoding='utf-8').read().replace('__DATA__',J))
    print(r['id'],'récitation',round(L,1),'total',DUR,[s[0] for s in seg])
