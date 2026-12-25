# miniature 1280x720 (YouTube) : python3 thumb169.py -> out/<ID>_1280x720.png  (25/12/2026)
import asyncio, os
exec(open('cfg.py', encoding='utf-8').read())
H = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Anton;src:url(node_modules/@fontsource/anton/files/anton-latin-400-normal.woff2)}}
@font-face{{font-family:Anton;src:url(node_modules/@fontsource/anton/files/anton-latin-ext-400-normal.woff2);unicode-range:U+0100-024F}}
@font-face{{font-family:Inter;font-weight:800;src:url(node_modules/@fontsource/inter/files/inter-latin-800-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1280px;height:720px;overflow:hidden;background:#0b0906}}
.t{{font-family:Anton;text-transform:uppercase;line-height:1.02;text-align:left}}
</style></head><body>
<img src="hd/{THUMB['img']}.jpg" style="position:absolute;left:0;top:0;width:1280px;height:720px;object-fit:cover;object-position:50% 45%;filter:blur(18px) brightness(.55);transform:scale(1.1)">
<img src="hd/{THUMB['img']}.jpg" style="position:absolute;right:0;top:0;width:560px;height:720px;object-fit:cover;object-position:{THUMB.get('pos','50% 50%')};filter:contrast(1.1) brightness(.92)">
<div style="position:absolute;inset:0;background:linear-gradient(to right,#0b0906 0%,rgba(11,9,6,.92) 48%,rgba(11,9,6,.2) 62%,rgba(11,9,6,0) 100%)"></div>
<div style="position:absolute;left:60px;top:70px;font-family:Inter;font-weight:800;font-size:20px;letter-spacing:.24em;color:#FBF6EA;background:#0F5B46;padding:.45em .9em">HADITHS · {TAG}</div>
<div id="l1" class="t" style="position:absolute;left:60px;width:700px;top:190px;font-size:96px;color:#FBF8F0;text-shadow:0 6px 24px rgba(0,0,0,.6)">{THUMB['L1']}</div>
<div style="position:absolute;left:40px;top:480px;padding:18px 24px 10px;background:#0F5B46;transform:rotate(-2deg);box-shadow:0 14px 30px rgba(0,0,0,.45)"><div id="l2" class="t" style="font-size:72px;color:#EDCB85;white-space:nowrap">{THUMB['L2']}</div></div>
<img src="img/logo.png" style="position:absolute;left:60px;bottom:30px;width:70px">
<div style="position:absolute;inset:0;background:url(img/grain.png);background-size:600px;opacity:.3;mix-blend-mode:overlay"></div>
<script>const a=document.getElementById('l1');let f=96;while(a.getBoundingClientRect().height>270&&f>40){{f-=2;a.style.fontSize=f+'px'}}
const b=document.getElementById('l2');let g=72;const r=()=>{{const x=document.createRange();x.selectNodeContents(b);return x.getBoundingClientRect().width}};while(r()>720&&g>30){{g-=2;b.style.fontSize=g+'px'}}</script>
</body></html>'''
open('thumb169.html', 'w', encoding='utf-8').write(H)
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files']); pg = await b.new_page(viewport={'width': 1280, 'height': 720})
        await pg.goto('file://' + os.path.abspath('thumb169.html')); await pg.wait_for_timeout(600)
        os.makedirs('out', exist_ok=True); await pg.screenshot(path=f'out/{ID}_1280x720.png'); await b.close()
asyncio.run(m())
