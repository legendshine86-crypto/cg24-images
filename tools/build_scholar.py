import json, re, pathlib
P = pathlib.Path('/home/claude/chaenggim/project')
src = (P/'ReelWage10.dc.html').read_text(encoding='utf-8')
m = re.search(r'<div style="width: 1080px.*?</x-dc>', src, re.S)
HEAD, TAIL = src[:m.start()], src[m.end()-len('</x-dc>'):]
WRAP = '<div style="width: 1080px; height: 1920px; box-sizing: border-box; padding: 250px 80px 400px; background: #EAF2FF; color: #16202E; font-family: \'Noto Sans KR\', sans-serif; display: flex; flex-direction: column; word-break: keep-all">'
def chip(t): return f'''<div style="display: flex; align-items: center; gap: 20px">
<div style="background: #1B64DA; color: #FFFFFF; border-radius: 999px; padding: 10px 28px; font-size: 32px; font-weight: 900">챙김24</div>
<div style="font-size: 30px; font-weight: 700; color: #4E5968">{t}</div>
</div>'''
cover = '''<div style="width: 1080px; height: 1920px; box-sizing: border-box; padding: 96px; background: #1B64DA; color: #FFFFFF; font-family: 'Noto Sans KR', sans-serif; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 56px; text-align: center; word-break: keep-all">
<div style="background: #16202E; color: #FFFFFF; border-radius: 24px; padding: 14px 40px; font-size: 52px; font-weight: 900">1월 7일 18시 마감</div>
<h1 style="margin: 0; font-size: 112px; line-height: 1.3; font-weight: 900; letter-spacing: -2px">국가장학금<br>1차 신청<br>총정리</h1>
<div style="font-size: 48px; font-weight: 700; opacity: 0.92">2027년부터 구간이 바뀌어요</div>
<div style="background: #FFFFFF; color: #1B64DA; border-radius: 999px; padding: 14px 40px; font-size: 40px; font-weight: 900">챙김24</div>
</div>'''
def daterow(k, v, hi=False):
    return f'''<div style="background: {'#1B64DA' if hi else '#FFFFFF'}; color: {'#FFFFFF' if hi else '#16202E'}; border-radius: 24px; padding: 24px 32px; display: flex; justify-content: space-between; align-items: center">
<div style="font-size: 34px; font-weight: 700">{k}</div><div style="font-size: 40px; font-weight: 900">{v}</div></div>'''
def check(n, t, s):
    return f'''<div style="display: flex; gap: 22px; align-items: flex-start">
<div style="width: 56px; height: 56px; border-radius: 50%; background: #1B64DA; color: #FFFFFF; font-size: 32px; font-weight: 900; display: flex; align-items: center; justify-content: center; flex-shrink: 0">{n}</div>
<div style="display: flex; flex-direction: column; gap: 6px"><div style="font-size: 38px; font-weight: 900">{t}</div><div style="font-size: 30px; line-height: 1.4; color: #4E5968">{s}</div></div></div>'''
dates = f'''{WRAP}
{chip('마감 임박')}
<h1 style="margin: 24px 0 0; font-size: 68px; line-height: 1.2; font-weight: 900; letter-spacing: -1px">국가장학금 1차,<br>날짜 2개만 기억하세요</h1>
<div style="margin-top: 40px; display: flex; flex-direction: column; gap: 16px">
{daterow('학생 신청', '1월 7일(목) 18시', True)}
{daterow('서류·가구원 동의', '1월 14일(목) 18시')}
</div>
<div style="margin-top: 48px; display: flex; flex-direction: column; gap: 32px">
{check(1, '신청만 하면 끝이 아니에요', '가구원 정보제공 동의와 서류 확인까지 끝나야 심사가 시작돼요')}
{check(2, '재학생은 1차가 원칙', '2차 신청은 재학 중 2번까지만 구제돼요')}
{check(3, '고3·재수생도 지금 신청', '2027년 입학 예정자도 1차 신청 대상이에요')}
</div>
<div style="margin-top: auto; font-size: 26px; color: #4E5968">한국장학재단 누리집·앱에서 신청 · 마감일은 18시까지만 접수</div>
</div>'''
def trow(new, old, amt, hi=False, muted=False):
    bg = '#1B64DA' if hi else '#FFFFFF'; fg = '#FFFFFF' if hi else ('#8B95A1' if muted else '#16202E')
    return f'''<div style="display: grid; grid-template-columns: 230px 1fr 280px; align-items: center; background: {bg}; color: {fg}; border-radius: 20px; padding: 20px 28px">
<div style="font-size: {'34px' if len(new)>2 else '40px'}; font-weight: 900; white-space: nowrap">{new}</div><div style="font-size: 30px; font-weight: 700; opacity: 0.85">{old}</div><div style="text-align: right; font-size: 38px; font-weight: 900">{amt}</div></div>'''
table = f'''{WRAP}
{chip('2027년 달라지는 것')}
<h1 style="margin: 24px 0 0; font-size: 68px; line-height: 1.2; font-weight: 900; letter-spacing: -1px">10구간 → 5구간,<br>내 장학금은 얼마?</h1>
<div style="margin-top: 36px; display: grid; grid-template-columns: 230px 1fr 280px; padding: 0 28px; font-size: 26px; font-weight: 700; color: #4E5968"><div>새 구간</div><div>예전 구간</div><div style="text-align: right">연간 최대 (Ⅰ유형)</div></div>
<div style="margin-top: 12px; display: flex; flex-direction: column; gap: 12px">
{trow("기초·차상위", "", "등록금 전액", True)}
{trow('가', '1~3구간', '600만 원')}
{trow('나', '4~6구간', '440만 원')}
{trow('다', '7~8구간', '360만 원')}
{trow('라', '9구간', '100만 원')}
{trow('마', '10구간', '지원 없음', muted=True)}
</div>
<div style="margin-top: 32px; background: #DCE8FF; border-radius: 24px; padding: 26px 32px; font-size: 32px; line-height: 1.45; font-weight: 700">구간 이름만 바뀌고 금액 기준은 같아요.<br>다자녀 가구는 금액이 더 높아요.</div>
<div style="margin-top: auto; font-size: 26px; color: #4E5968">출처 한국장학재단 학자금 지원구간 개편 안내 · 교육부(2026.11.23.)</div>
</div>'''
cv = json.loads((P/'canvas.json').read_text(encoding='utf-8'))
items = [('ReelScholarCover','국가장학금 릴스 표지','릴스 · 국가장학금 1차 표지',cover),('ReelScholarDates','국가장학금 릴스 일정','릴스 · 국가장학금 1차 일정·체크',dates),('ReelScholarTable','국가장학금 릴스 구간표','릴스 · 국가장학금 구간표',table)]
for i,(name,title,bt,b) in enumerate(items):
    fn=name+'.dc.html'
    (P/fn).write_text(re.sub(r'<title>.*?</title>', f'<title>{title}</title>', HEAD)+b+'\n'+TAIL, encoding='utf-8')
    cv['boards'][fn]={"x":(i+2)*1160,"y":9120,"w":1080,"h":1920,"title":bt}
    if fn not in cv['order']: cv['order'].append(fn)
(P/'canvas.json').write_text(json.dumps(cv, ensure_ascii=False, separators=(',',':')), encoding='utf-8')
