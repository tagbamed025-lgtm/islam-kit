import glob,os,re,shutil,numpy as np
from rembg import remove,new_session
from PIL import Image
s=new_session('isnet-general-use'); R='/home/claude/islam-kit/images/par_contenu/'
for p in sorted(glob.glob('/home/claude/z/*/*.png')):
    b=os.path.basename(p); id_,_,n=b[:-7].split('_'); os.makedirs(R+id_,exist_ok=True); shutil.copy(p,R+id_)
    if n=='nuage-lampes': continue
    im=remove(Image.open(p).convert('RGB'),session=s); a=np.array(im); ys,xs=np.where(a[...,3]>20); m=8
    im.crop((max(xs.min()-m,0),max(ys.min()-m,0),min(xs.max()+m,im.width),min(ys.max()+m,im.height))).save(f'{R}{id_}/{id_}_cut_{n}.png')
