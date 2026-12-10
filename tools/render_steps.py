"""단계형 릴스 렌더: render_steps.py OUTDIR NAME[:outname] ...
각 보드의 data-step 요소를 하나씩 드러낸 프레임 + data-end 엔드카드 프레임을 찍고 ffmpeg로 이어 붙인다."""
import re, sys, base64, pathlib, asyncio, subprocess
from playwright.async_api import async_playwright
P = pathlib.Path('/home/claude/chaenggim/project'); OUT = pathlib.Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
BGM = '/home/claude/chaenggim/audio/cg24_bgm_01.m4a'
LOGO = 'data:image/png;base64,' + base64.b64encode(pathlib.Path('/home/claude/chaenggim/out/chaenggim24_profile_A_blue.png').read_bytes()).decode()
T0, TSTEP, THOLD, TEND = 1.2, 0.7, 2.6, 1.6
SHOW = '''(k)=>{document.querySelectorAll('[data-step]').forEach(e=>{e.style.visibility=(+e.dataset.step<=k)?'visible':'hidden'});
document.querySelectorAll('[data-end]').forEach(e=>{e.style.display=(k>=99)?'block':'none'});}'''
async def frames(b, name):
    src = (P/f'{name}.dc.html').read_text(encoding='utf-8')
    body = re.search(r'<div style="width: 1080px.*(?=</x-dc>)', src, re.S).group(0).replace("'Noto Sans KR'", "'Noto Sans CJK KR'").replace('url(LOGO)', f'url({LOGO})')
    pg = await b.new_page(viewport={'width':1080,'height':1920})
    await pg.set_content('<html><body style="margin:0">'+body+'</body></html>'); await pg.wait_for_timeout(200)
    n = await pg.evaluate("()=>Math.max(...[...document.querySelectorAll('[data-step]')].map(e=>+e.dataset.step))")
    seq = []
    for k in list(range(n+1)) + [99]:
        await pg.evaluate(SHOW, k)
        f = OUT/f'{name}_f{k:02d}.png'; await pg.screenshot(path=str(f))
        seq.append((f, T0 if k == 0 else TEND if k == 99 else (TSTEP if k < n else TSTEP + THOLD)))
    await pg.evaluate(SHOW, n); await pg.screenshot(path=str(OUT/f'{name}.png'))
    bottom = await pg.evaluate("()=>Math.max(...[...document.querySelectorAll('[data-step]')].map(e=>e.getBoundingClientRect().bottom))")
    await pg.close(); return seq, bottom
def encode(seq, out):
    lst = out.with_suffix('.txt')
    lst.write_text(''.join(f"file '{f}'\nduration {d}\n" for f, d in seq) + f"file '{seq[-1][0]}'\n")
    total = sum(d for _, d in seq)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',str(lst),'-i',BGM,
        '-filter_complex',f'[0:v]scale=1080:1920,fps=30,format=yuv420p[v];[1:a]atrim=0:{total},afade=t=out:st={total-1.2:.2f}:d=1.2[a]',
        '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r','30',
        '-c:a','aac','-b:a','160k','-movflags','+faststart','-t',str(total),str(out)], check=True)
    return total
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for arg in sys.argv[2:]:
            name, _, outname = arg.partition(':')
            seq, bottom = await frames(b, name)
            total = encode(seq, OUT/f'{outname or name}.mp4')
            print(name, f'{total:.1f}s', 'content bottom', round(bottom), '(safe <= 1520)')
        await b.close()
asyncio.run(main())
