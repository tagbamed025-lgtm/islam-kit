# usage : rend.py  (dans le dossier vidéo) — rendu par tronçons de 15 s, 2 en parallèle, reprise automatique
import asyncio,json,os,subprocess,sys
from playwright.async_api import async_playwright
import cv2,numpy as np,ctypes
G=ctypes.CDLL(os.path.join(os.path.dirname(os.path.realpath(__file__)),'grain.so')) if os.path.exists(os.path.join(os.path.dirname(os.path.realpath(__file__)),'grain.so')) else ctypes.CDLL('/home/claude/travail/engine/grain.so')
G.init.argtypes=[ctypes.c_float];G.init(.42*22/255);GR=np.ascontiguousarray(cv2.resize(cv2.imread('img/grain.png'),(600,600)))
VP=ctypes.c_void_p
def post(d,f):
    im=cv2.imdecode(np.frombuffer(d,np.uint8),1)
    G.apply(im.ctypes.data_as(VP),1920,1080,GR.ctypes.data_as(VP),600,600,(f*137)%200-100-200,(f*271)%200-100-200)
    return cv2.cvtColor(im,cv2.COLOR_BGR2RGB).tobytes()
FPS=30;DUR=json.load(open('data.json'))['DUR'];N=round(DUR*FPS);S=450;os.makedirs('seg',exist_ok=True)
Q=[(i,i*S,min(N,(i+1)*S)) for i in range((N+S-1)//S)]
async def chunk(p,i,a,b):
    out=f'seg/{i:03d}.mp4'
    if os.path.exists(out): return
    br=await p.chromium.launch(args=['--allow-file-access-from-files'])
    ff=None
    try:
        pg=await br.new_page(viewport={'width':1920,'height':1080})
        await pg.goto('file://'+os.getcwd()+'/index.html');await pg.wait_for_function('window.READY===true')
        await pg.wait_for_function('[...document.images].every(i=>i.complete&&i.naturalWidth>0)',timeout=120000);await pg.wait_for_timeout(500)
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset',os.environ.get('PRESET','superfast'),'-crf','22','-pix_fmt','yuv420p',out+'.tmp.mp4'],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
        await pg.evaluate("document.getElementById('grain').style.display='none'");cdp=await pg.context.new_cdp_session(pg);import base64
        for f in range(a,b):
            await pg.evaluate(f'render({f/FPS})')
            r=await cdp.send('Page.captureScreenshot',{'format':'jpeg','quality':93,'optimizeForSpeed':True})
            d=base64.b64decode(r['data']);await asyncio.get_running_loop().run_in_executor(None,lambda d=d,f=f:ff.stdin.write(post(d,f)))
        ff.stdin.close();ff.wait();os.replace(out+'.tmp.mp4',out);print(i,'ok',flush=True)
    finally:
        try: await asyncio.wait_for(br.close(),10)
        except Exception: pass
async def worker(p):
    while Q:
        c=Q.pop(0)
        for k in range(4):
            try: await chunk(p,*c);break
            except Exception as e: print('REPRISE',c,str(e)[:80],flush=True);await asyncio.sleep(3)
async def main():
    async with async_playwright() as p: await asyncio.gather(*[worker(p) for _ in range(int(sys.argv[1]) if len(sys.argv)>1 else 2)])
    n=(N+S-1)//S;assert all(os.path.exists(f'seg/{i:03d}.mp4') for i in range(n)),'tronçon manquant'
    open('seg/l.txt','w').write(''.join(f"file '{i:03d}.mp4'\n" for i in range(n)))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','seg/l.txt','-c','copy','vid_F.mp4'],check=True)
asyncio.run(main())
