import json, re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
P = pathlib.Path('/home/claude/chaenggim/project')
src = (P/'ReelWage10.dc.html').read_text(encoding='utf-8')
m = re.search(r'<div style="width: 1080px.*?</x-dc>', src, re.S)
RHEAD, RTAIL = src[:m.start()], src[m.end()-len('</x-dc>'):]
CTAIL = RTAIL.replace('"height":1920', '"height":1350')
F = "font-family: 'Noto Sans KR', sans-serif; word-break: keep-all"
# ---------- carousel (1080x1350) ----------
CW = f'<div style="width: 1080px; height: 1350px; box-sizing: border-box; padding: 72px 80px; background: #EAF2FF; color: #16202E; {F}; display: flex; flex-direction: column">'
def top(label, n, tot=6): return f'''<div style="display: flex; justify-content: space-between; align-items: center">
<div style="background: #1B64DA; color: #FFFFFF; border-radius: 999px; padding: 12px 32px; font-size: 34px; font-weight: 700">{label}</div>
<div style="font-size: 32px; font-weight: 700; color: #4E5968">{n} / {tot}</div></div>'''
FOOT = '''<div style="margin-top: auto; display: flex; justify-content: space-between; align-items: center">
<div style="font-size: 30px; color: #4E5968">출처와 기준일은 마지막 장에</div><div style="font-size: 34px; font-weight: 900">챙김24</div></div>'''
def big(n, title, lines, who):
    li = ''.join(f'<div style="display: flex; gap: 18px; font-size: 36px; line-height: 1.45"><div style="color: #1B64DA; font-weight: 900">✓</div><div>{l}</div></div>' for l in lines)
    return f'''{CW}
{top('놓치기 쉬운 것 '+str(n), n+1)}
<div style="margin-top: 44px; width: 96px; height: 96px; border-radius: 50%; background: #1B64DA; color: #FFFFFF; font-size: 56px; font-weight: 900; display: flex; align-items: center; justify-content: center">{n}</div>
<h2 style="margin: 28px 0 0; font-size: 72px; line-height: 1.22; font-weight: 900; letter-spacing: -1px">{title}</h2>
<div style="margin-top: 36px; background: #FFFFFF; border-radius: 28px; padding: 34px 40px; display: flex; flex-direction: column; gap: 18px">{li}</div>
<div style="margin-top: 24px; background: #DCE8FF; border-radius: 24px; padding: 24px 36px; font-size: 32px; font-weight: 700">이런 분: {who}</div>
{FOOT}
</div>'''
# ---------- reels (1080x1920) ----------
RW = f'<div style="width: 1080px; height: 1920px; box-sizing: border-box; padding: 250px 80px 400px; background: #EAF2FF; color: #16202E; {F}; display: flex; flex-direction: column">'
def chip(t): return f'''<div style="display: flex; align-items: center; gap: 20px"><div style="background: #1B64DA; color: #FFFFFF; border-radius: 999px; padding: 10px 28px; font-size: 32px; font-weight: 900">챙김24</div><div style="font-size: 30px; font-weight: 700; color: #4E5968">{t}</div></div>'''
def rcover(badge, h1, sub): return f'''<div style="width: 1080px; height: 1920px; box-sizing: border-box; padding: 96px; background: #1B64DA; color: #FFFFFF; {F}; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 56px; text-align: center">
<div style="background: #16202E; color: #FFFFFF; border-radius: 24px; padding: 14px 40px; font-size: 52px; font-weight: 900">{badge}</div>
<h1 style="margin: 0; font-size: 108px; line-height: 1.3; font-weight: 900; letter-spacing: -2px">{h1}</h1>
<div style="font-size: 46px; font-weight: 700; opacity: 0.92">{sub}</div>
<div style="background: #FFFFFF; color: #1B64DA; border-radius: 999px; padding: 14px 40px; font-size: 40px; font-weight: 900">챙김24</div></div>'''
def crow(label, a, b):
    return f'''<div style="display: flex; flex-direction: column; align-items: center; gap: 14px">
<div style="font-size: 34px; font-weight: 700; color: #4E5968">{label}</div>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 32px; width: 100%">
<div style="background: #FFFFFF; border-radius: 24px; padding: 22px 12px; text-align: center; font-size: 40px; font-weight: 900; line-height: 1.3">{a}</div>
<div style="background: #1B64DA; color: #FFFFFF; border-radius: 24px; padding: 22px 12px; text-align: center; font-size: 40px; font-weight: 900; line-height: 1.3">{b}</div></div></div>'''
