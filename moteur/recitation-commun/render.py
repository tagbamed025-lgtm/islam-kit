# usage : render.py <dossier> snap t1 t2… | thumb | <part> <parts>
import sys,asyncio,subprocess,math,json,os
from playwright.async_api import async_playwright
os.chdir(sys.argv[1]); D=json.load(open('data.json')); FPS=30; N=math.ceil(D['DUR']*FPS)
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(args=['--allow-file-access-from-files']); m=sys.argv[2]
        if m=='thumb':
            os.makedirs('out',exist_ok=True)
            for f,w,h in (('v',1080,1920),('h',1280,720)):
                pg=await br.new_page(viewport={'width':w,'height':h}); await pg.goto('file://'+os.path.abspath('thumb.html')+'?f='+f); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(700)
                await pg.screenshot(path=f"out/{D['id']}_{w}x{h}.png",clip={'x':0,'y':0,'width':w,'height':h})
            return await br.close()
        pg=await br.new_page(viewport={'width':1080,'height':1920}); await pg.goto('file://'+os.path.abspath('index.html')); await pg.evaluate('window.READY'); await pg.wait_for_timeout(600)
        if m=='snap':
            os.makedirs('snaps',exist_ok=True)
            for i,t in enumerate(sys.argv[3:]): await pg.evaluate(f'render({t})'); await pg.screenshot(path=f'snaps/{i:02d}.jpg',type='jpeg',quality=80)
        else:
            k,P=int(m),int(sys.argv[3]); ff=subprocess.Popen(['ffmpeg','-v','quiet','-y','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',f'part{k}.mp4'],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
            for f in range(N*k//P,N*(k+1)//P): await pg.evaluate(f'render({f/FPS})'); ff.stdin.write(await pg.screenshot(type='jpeg',quality=93))
            ff.stdin.close(); ff.wait()
        await br.close()
asyncio.run(main())
