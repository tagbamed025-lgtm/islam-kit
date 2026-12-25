# cuit contrast(1.06) saturate(1.04) dans hd/*.jpg depuis raw/ (une seule fois)
import cv2,numpy as np,glob,os
m=np.array([[.213+.787*1.04,.715-.715*1.04,.072-.072*1.04],[.213-.213*1.04,.715+.285*1.04,.072-.072*1.04],[.213-.213*1.04,.715-.715*1.04,.072+.928*1.04]],np.float32)
for f in glob.glob('raw/*.png'):
    i=cv2.imread(f);i=cv2.LUT(i,np.clip((np.arange(256)-127.5)*1.06+127.5,0,255).astype(np.uint8))
    i=np.clip(cv2.transform(i.astype(np.float32),m[::-1,::-1]),0,255).astype(np.uint8)
    cv2.imwrite('hd/'+os.path.basename(f)[:-4]+'.jpg',cv2.resize(i,(2508,1412),interpolation=cv2.INTER_LANCZOS4),[1,94])
open('hd/.cuit','w').write('1')
