import cv2,glob,os,json,shutil,subprocess as sp,numpy as np,soundfile as sf
from scipy import ndimage as nd
T='/home/claude/travail/';I='/home/claude/out/lot3/imgs/'
L={v['id']:v for v in json.load(open('/home/claude/out/lot3/lot.json'))}
CROP={'VID-26_08':(0,.2,.63),'VID-27_07':(0,.03,.77),'VID-25_07':(0,.0,.755),'VID-24_09':(0,.42,.55),'VID-29_01':(.1,0,.6)}
REC={'VID-24':['025062'],'VID-25':['009128','015009'],'VID-26':['097003'],'VID-27':['039030'],'VID-29':['017081']}
for ID,v in L.items():
    k=ID[:6];fs=sorted(glob.glob(I+k+'*/*.png'));n=len(fs)
    for i,f in enumerate(fs[:-1],1):
        im=cv2.imread(f);h,w=im.shape[:2];b=os.path.basename(f)[:-4]
        if b in CROP: x,y,s=CROP[b];im=im[int(y*h):int((y+s)*h),int(x*w):int((x+s)*w)];im=cv2.resize(im,(1672,941),interpolation=cv2.INTER_LANCZOS4)
        cv2.imwrite(f'{T}{ID}/raw/V{i:02d}.png',im)
    for j,p in enumerate(v['reup']): shutil.copy(p,f'{T}{ID}/raw/V{n+j:02d}.png')
    i=cv2.imread(fs[-1])
    if k=='VID-25': i=i[45:-45,45:-45]
    A=cv2.cvtColor(i,cv2.COLOR_BGR2LAB).astype(np.float32)
    if k=='VID-25':   # fond dégradé : fond estimé par ajustement polynomial, puis grabCut
        H,W=A.shape[:2];Y,X=np.mgrid[0:H,0:W]/H;m=np.ones((H,W),bool);m[int(.0*H):,int(.15*W):int(.88*W)]=0
        m|=(Y<.72)&(X<.36);m|=(Y<.72)&(X>.8)
        F=np.stack([np.ones_like(X),X,Y,X*Y,X*X,Y*Y],2)
        B=np.stack([F@np.linalg.lstsq(F[m],A[...,c][m],rcond=None)[0] for c in range(3)],2)
        D=np.sqrt(((A-B)**2).sum(2));cv2.imwrite('/tmp/D.png',np.clip(D*6,0,255).astype(np.uint8))
        g=np.where(D>16,cv2.GC_PR_FGD,cv2.GC_PR_BGD).astype(np.uint8);g[D>34]=1;g[D<4]=0
        cv2.grabCut(i,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);fg=((g==1)|(g==3)).astype(np.uint8)
        fg=nd.binary_fill_holes(cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))).astype(np.uint8) if 0 else fg
    else:
        bg=np.median(np.concatenate([A[:40].reshape(-1,3),A[-40:].reshape(-1,3)]),0);D=np.sqrt(((A-bg)**2).sum(2))
        lab,_=nd.label(D<9);bo=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0};fg=(~np.isin(lab,list(bo))).astype(np.uint8)
    l2,q=nd.label(fg);s2=np.bincount(l2.ravel());fg=np.isin(l2,[a for a in range(1,q+1) if s2[a]>1500]).astype(np.uint8)
    if k!='VID-25': fg=cv2.erode(fg,np.ones((3,3),np.uint8))
    o=np.dstack([i,cv2.GaussianBlur(fg*255,(0,0),.9)]);y,x=np.where(o[...,3]>10);o=o[y.min():y.max()+1,x.min():x.max()+1]
    cv2.imwrite(f'{T}{ID}/cut/OBJ.png',o);print(ID,n,o.shape)
    a=o[...,3:]/255;cv2.imwrite(f'/tmp/c_{k}.png',(np.array([170,80,170])*(1-a)+o[...,:3]*a).astype(np.uint8))
    for j,r in enumerate(REC[k],1):
        out=f"{T}{ID}/audio/recit{j if len(REC[k])>1 else ''}.wav";src=f'{T}recit/A_{r}.mp3'
        e=sp.run(['ffmpeg','-i',src,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;lu=float([l for l in e.split('\n') if l.strip().startswith('I:')][-1].split()[1])
        sp.run(['ffmpeg','-v','error','-y','-i',src,'-af',f'volume={-14.5-lu}dB,alimiter=limit=0.84:level=disabled,afade=t=in:d=0.02','-ar','48000','-ac','2',out],check=True)
        print('  recit',r,lu,round(sf.info(out).duration,2))
