import cv2,numpy as np
from rembg import remove,new_session
from PIL import Image
s=new_session('isnet-general-use');R='/home/claude/islam-kit/images/par_contenu/'
for id_,k,n in [('COMP-16-umayr','S02','dattes-sol'),('COMP-21-fatima','S02','farine-ble'),('COMP-21-fatima','S01','meule')]:
    im=Image.open(f'{R}{id_}/{id_}_{k}_{n}_01.png').convert('RGB');rgb=np.array(im)
    base=np.array(remove(im,session=s))[...,3]
    lab=cv2.cvtColor(rgb,cv2.COLOR_RGB2LAB).astype(int);bg=np.median(np.concatenate([lab[:40].reshape(-1,3),lab[-40:].reshape(-1,3)]),0)
    chroma=np.hypot(lab[...,1]-bg[1],lab[...,2]-bg[2]);
    a2=np.clip((chroma-3.5)/5,0,1)*255
    m=(a2>120).astype(np.uint8);k_,l,st,_=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((5,5),np.uint8)));keep=np.isin(l,[i for i in range(1,k_) if st[i,4]>400]);a2=a2*keep
    solid=((np.maximum(a2,base))>128).astype(np.uint8)
    c,_=cv2.findContours(cv2.morphologyEx(solid,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    f=np.zeros_like(solid);cv2.drawContours(f,[x for x in c if cv2.contourArea(x)>20000],-1,255,-1);f=cv2.erode(f,np.ones((5,5),np.uint8))
    a=np.maximum(np.maximum(a2,base),f if n!='farine-ble' else 0).astype(np.uint8)
    if n=='farine-ble':
        dark=(np.abs(lab[...,0]-bg[0])>60); a=np.maximum(a,(dark*255).astype(np.uint8))
    a=cv2.GaussianBlur(a,(0,0),.8);ys,xs=np.where(a>20)
    Image.fromarray(np.dstack([rgb,a])[ys.min():ys.max(),xs.min():xs.max()]).save(f'{R}{id_}/{id_}_cut_{n}.png')
