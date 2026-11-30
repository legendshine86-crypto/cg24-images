import re, sys, pathlib, asyncio
from playwright.async_api import async_playwright
P = pathlib.Path('/home/claude/chaenggim/project')
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width':1080,'height':1350})
        for fn in sorted(P.glob('Pass*.dc.html')):
            body = re.search(r'<div style="width: 1080px.*(?=</x-dc>)', fn.read_text(encoding='utf-8'), re.S).group(0)
            body = body.replace("'Noto Sans KR'", "'Noto Sans CJK KR'")
            await pg.set_content('<html><body style="margin:0">'+body+'</body></html>')
            r = await pg.evaluate('''()=>{const root=document.body.firstElementChild;const rb=root.getBoundingClientRect();let maxB=0,maxR=0;root.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect();maxB=Math.max(maxB,r.bottom);maxR=Math.max(maxR,r.right)});const kids=[...root.children];const last=kids[kids.length-1],prev=kids[kids.length-2];return {maxBottom:Math.round(maxB),maxRight:Math.round(maxR),gapBeforeFooter:Math.round(last.getBoundingClientRect().top-prev.getBoundingClientRect().bottom)}}''')
            print(fn.name, r)
            await pg.screenshot(path=f'/tmp/{fn.stem}.png')
        await b.close()
asyncio.run(main())
