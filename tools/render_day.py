import re, sys, base64, pathlib, asyncio
from playwright.async_api import async_playwright
P = pathlib.Path('/home/claude/chaenggim/project'); OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
names = sys.argv[2:]
LOGO = 'data:image/png;base64,' + base64.b64encode(pathlib.Path('/home/claude/chaenggim/out/chaenggim24_profile_A_blue.png').read_bytes()).decode()
JS = '''()=>{const root=document.body.firstElementChild;const rb=root.getBoundingClientRect();let maxB=0,maxR=0;root.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect();maxB=Math.max(maxB,r.bottom);maxR=Math.max(maxR,r.right)});return {h:Math.round(rb.height),maxBottom:Math.round(maxB),maxRight:Math.round(maxR)}}'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for n in names:
            src = (P/f'{n}.dc.html').read_text(encoding='utf-8')
            body = re.search(r'<div style="width: 1080px.*(?=</x-dc>)', src, re.S).group(0).replace("'Noto Sans KR'", "'Noto Sans CJK KR'").replace('url(LOGO)', f'url({LOGO})')
            h = 1920 if 'height: 1920px' in body[:200] else 1350
            pg = await b.new_page(viewport={'width':1080,'height':h})
            await pg.set_content('<html><body style="margin:0">'+body+'</body></html>')
            await pg.wait_for_timeout(200)
            print(n, await pg.evaluate(JS))
            await pg.screenshot(path=str(OUT/f'{n}.png')); await pg.close()
        await b.close()
asyncio.run(main())
