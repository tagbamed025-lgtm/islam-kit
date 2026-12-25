import cv2,numpy as np
from scipy import ndimage as nd
J={'VID-19-abu-sufyan':(14,0,0),'VID-20-umm-salama':(14,1,0),'VID-21-amr-ibn-al-as':(14,0,1),'VID-22-salama-akwa':(15,1,1),'VID-23-hatib':(14,0,0)}
for d,(n,holes,rot) in J.items():
    p=f'{d}/raw/V{n:02d}.png';i=cv2.imread(p);L=cv2.cvtColor(i,cv2.COLOR_BGR2LAB).astype(np.float32)
    bg=np.median(np.concatenate([L[:40].reshape(-1,3),L[-40:].reshape(-1,3)]),0);D=np.sqrt(((L-bg)**2).sum(2))
    m=D<9;lab,k=nd.label(m);keep=np.zeros_like(m)
    border=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
    sz=np.bincount(lab.ravel())
    for q in range(1,k+1):
        if q in border or (holes and sz[q]>1500): keep|=lab==q
    fg=(~keep).astype(np.uint8);l2,k2=nd.label(fg);s2=np.bincount(l2.ravel());fg=np.isin(l2,[q for q in range(1,k2+1) if s2[q]>1500]).astype(np.uint8)
    if d!='VID-22-salama-akwa': fg=cv2.erode(fg,np.ones((3,3),np.uint8))
    a=cv2.GaussianBlur(fg*255,(0,0),.9);o=np.dstack([i,a])
    if rot: o=cv2.rotate(o,cv2.ROTATE_90_CLOCKWISE if d.startswith('VID-22') else cv2.ROTATE_90_COUNTERCLOCKWISE)
    y,x=np.where(o[...,3]>10);o=o[y.min():y.max()+1,x.min():x.max()+1]
    cv2.imwrite(f'{d}/cut/OBJ.png',o);print(d,o.shape)
    h,w=o.shape[:2];b=np.full((h,w,3),(60,110,60),np.uint8);al=o[...,3:]/255;cv2.imwrite(f'/tmp/c_{d[:6]}.png',(b*(1-al)+o[...,:3]*al).astype(np.uint8))
