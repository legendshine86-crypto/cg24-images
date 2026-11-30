import re, pathlib, asyncio
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw
P = pathlib.Path('/home/claude/chaenggim/project'); OUT = pathlib.Path('/home/claude/chaenggim/out'); OUT.mkdir(exist_ok=True)
names = {'ProfileA':'chaenggim24_profile_A_blue.png','ProfileB':'chaenggim24_profile_B_light.png','ProfileC':'chaenggim24_profile_C_navy.png'}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1080})
        for k, out in names.items():
            body = re.search(r'<div style="width: 1080px.*(?=</x-dc>)', (P/f'{k}.dc.html').read_text(encoding='utf-8'), re.S).group(0).replace("'Noto Sans KR'", "'Noto Sans CJK KR'")
            await pg.set_content('<html><body style="margin:0">'+body+'</body></html>')
            await pg.screenshot(path=str(OUT/out))
        await b.close()
asyncio.run(main())
sheet = Image.new('RGB', (3*360+40, 360+20+120), 'white')
for i, out in enumerate(names.values()):
    im = Image.open(OUT/out).convert('RGB')
    for size, pos in ((340, (i*370+10, 10)), (80, (i*370+10, 380)), (40, (i*370+110, 400))):
        s = im.resize((size, size), Image.LANCZOS); mask = Image.new('L', (size, size), 0); ImageDraw.Draw(mask).ellipse((0,0,size-1,size-1), fill=255)
        sheet.paste(s, pos, mask)
sheet.save('/tmp/profile_sheet.png'); print('ok')
