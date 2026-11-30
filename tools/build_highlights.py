import json, re, pathlib, asyncio
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw
P = pathlib.Path('/home/claude/chaenggim/project'); OUT = pathlib.Path('/home/claude/chaenggim/out'); OUT.mkdir(exist_ok=True)
src = (P/'Energy1Cover.dc.html').read_text(encoding='utf-8')
m = re.search(r'<div style="width: 1080px.*?</x-dc>', src, re.S)
HEAD, TAIL = src[:m.start()], src[m.end()-len('</x-dc>'):].replace('"height":1440', '"height":1080')
def svg(paths): return f'<svg aria-hidden="true" width="540" height="540" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">{paths}</svg>'
items = [
 ('Hl1Deadline', '이달 마감', 'deadline', '<rect x="3" y="5" width="18" height="16" rx="2.5"></rect><path d="M8 3v4"></path><path d="M16 3v4"></path><path d="M3 10h18"></path><path d="M8.5 15.5l2.4 2.4 4.6-4.6"></path>'),
 ('Hl2Student', '대학생', 'student', '<path d="M2 9l10-5 10 5-10 5z"></path><path d="M6 11.2v4.6c0 1.6 2.7 3 6 3s6-1.4 6-3v-4.6"></path><path d="M22 9v6"></path>'),
 ('Hl3Jobseeker', '취준', 'jobseeker', '<path d="M6 3h8l5 5v13H6z"></path><path d="M14 3v5h5"></path><path d="M9.5 13h6"></path><path d="M9.5 17h6"></path>'),
 ('Hl4Worker', '직장인', 'worker', '<rect x="3" y="7" width="18" height="13" rx="2.5"></rect><path d="M9 7V5.5A1.5 1.5 0 0 1 10.5 4h3A1.5 1.5 0 0 1 15 5.5V7"></path><path d="M3 13h18"></path>'),
 ('Hl5Home', '자취', 'home', '<path d="M3.5 11.5L12 4l8.5 7.5"></path><path d="M6 10v10h12V10"></path><path d="M10 20v-5.5h4V20"></path>'),
 ('Hl6Marriage', '결혼', 'marriage', '<path d="M12 20.5s-7.5-4.6-7.5-10.4A4.1 4.1 0 0 1 12 7.6a4.1 4.1 0 0 1 7.5 2.5c0 5.8-7.5 10.4-7.5 10.4z"></path>'),
]
cv = json.loads((P/'canvas.json').read_text(encoding='utf-8'))
bodies = {}
for i, (name, label, slug, paths) in enumerate(items):
    body = f'''<div style="width: 1080px; height: 1080px; box-sizing: border-box; background: #1B64DA; display: flex; align-items: center; justify-content: center">
{svg(paths)}
</div>'''
    bodies[slug] = body
    fn = name + '.dc.html'
    (P/fn).write_text(HEAD.replace('<title>에너지바우처 표지</title>', f'<title>하이라이트 표지 {label}</title>') + body + '\n' + TAIL, encoding='utf-8')
    cv['boards'][fn] = {"x": i*1160, "y": 7920, "w": 1080, "h": 1080, "title": f'하이라이트 표지 · {label}'}
    if fn not in cv['order']: cv['order'].append(fn)
(P/'canvas.json').write_text(json.dumps(cv, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1080})
        for n, (slug, body) in enumerate(bodies.items(), 1):
            await pg.set_content('<html><body style="margin:0">'+body+'</body></html>')
            await pg.screenshot(path=str(OUT/f'chaenggim24_highlight_{n}_{slug}.png'))
        await b.close()
asyncio.run(main())
files = sorted(OUT.glob('chaenggim24_highlight_*.png'))
sheet = Image.new('RGB', (6*230+10, 330), 'white')
for i, f in enumerate(files):
    im = Image.open(f).convert('RGB')
    for size, pos in ((220, (i*230+10, 10)), (64, (i*230+88, 250))):
        s = im.resize((size, size), Image.LANCZOS); mask = Image.new('L', (size, size), 0); ImageDraw.Draw(mask).ellipse((0,0,size-1,size-1), fill=255)
        sheet.paste(s, pos, mask)
sheet.save('/tmp/hl_sheet.png'); print([f.name for f in files])
