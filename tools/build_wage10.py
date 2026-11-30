import json, re, pathlib
P = pathlib.Path('/home/claude/chaenggim/project')
src = (P/'ReelMinWage.dc.html').read_text(encoding='utf-8')
m = re.search(r'<div style="width: 1080px.*?</x-dc>', src, re.S)
HEAD, TAIL = src[:m.start()], src[m.end()-len('</x-dc>'):]
data = [(2017,6470,7.3),(2018,7530,16.4),(2019,8350,10.9),(2020,8590,2.9),(2021,8720,1.5),(2022,9160,5.1),(2023,9620,5.0),(2024,9860,2.5),(2025,10030,1.7),(2026,10320,2.9),(2027,10700,3.7)]
MAX = 10700
rows = []
for y, w, r in data:
    hi = y in (2018, 2027)
    lo = y == 2021
    col = '#1B64DA' if hi else '#9DBCF2'
    pct = w / MAX * 100
    rc = '#1B64DA' if hi else ('#E0484F' if lo else '#4E5968')
    rows.append(f'''<div style="display: flex; align-items: center; gap: 18px; height: 62px">
<div style="width: 104px; flex-shrink: 0; font-size: 34px; font-weight: {900 if y==2027 else 700}; color: {'#1B64DA' if y==2027 else '#16202E'}">{y}</div>
<div style="flex: 1; height: 100%; position: relative">
<div style="position: absolute; left: 0; top: 6px; bottom: 6px; width: {pct:.1f}%; background: {col}; border-radius: 12px; display: flex; align-items: center; justify-content: flex-end; padding-right: 18px; box-sizing: border-box; color: {'#FFFFFF' if hi else '#16202E'}; font-size: 30px; font-weight: 900">{w:,}원</div>
</div>
<div style="width: 112px; flex-shrink: 0; text-align: right; font-size: 30px; font-weight: 900; color: {rc}">+{r}%</div>
</div>''')
body = f'''<div style="width: 1080px; height: 1920px; box-sizing: border-box; padding: 250px 80px 400px; background: #EAF2FF; color: #16202E; font-family: 'Noto Sans KR', sans-serif; display: flex; flex-direction: column; word-break: keep-all">
<div style="display: flex; align-items: center; gap: 20px">
<div style="background: #1B64DA; color: #FFFFFF; border-radius: 999px; padding: 10px 28px; font-size: 32px; font-weight: 900">챙김24</div>
<div style="font-size: 30px; font-weight: 700; color: #4E5968">10년 비교</div>
</div>
<h1 style="margin: 24px 0 0; font-size: 68px; line-height: 1.2; font-weight: 900; letter-spacing: -1px">10년 동안 최저임금은<br>이렇게 변했다</h1>
<div style="margin-top: 28px; display: flex; justify-content: space-between; font-size: 26px; font-weight: 700; color: #4E5968"><div>연도 · 시급</div><div>전년 대비</div></div>
<div style="margin-top: 10px; display: flex; flex-direction: column; gap: 8px">
{chr(10).join(rows)}
</div>
<div style="margin-top: 28px; background: #1B64DA; color: #FFFFFF; border-radius: 28px; padding: 28px 36px; display: flex; flex-direction: column; gap: 10px">
<div style="font-size: 40px; font-weight: 900">시급 6,470원 → 10,700원 (+65%)</div>
<div style="font-size: 32px; font-weight: 700; opacity: 0.92">한 달 월급 135만 원 → 224만 원</div>
</div>
<div style="margin-top: 20px; font-size: 24px; color: #4E5968">출처 최저임금위원회·고용노동부 고시 · 월급은 주 40시간(월 209시간) 기준 계산</div>
</div>'''
cover = '''<div style="width: 1080px; height: 1920px; box-sizing: border-box; padding: 96px; background: #1B64DA; color: #FFFFFF; font-family: 'Noto Sans KR', sans-serif; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 56px; text-align: center; word-break: keep-all">
<h1 style="margin: 0; font-size: 112px; line-height: 1.3; font-weight: 900; letter-spacing: -2px">10년 동안<br>최저임금은<br>이렇게 변했다</h1>
<div style="font-size: 48px; font-weight: 700; opacity: 0.9">첫 알바 시급, 기억나세요?</div>
<div style="background: #FFFFFF; color: #1B64DA; border-radius: 999px; padding: 14px 40px; font-size: 40px; font-weight: 900">챙김24</div>
</div>'''
cv = json.loads((P/'canvas.json').read_text(encoding='utf-8'))
for i, (name, title, btitle, b) in enumerate([('ReelWage10Cover','최저임금 10년 릴스 표지','릴스 · 최저임금 10년 변화 표지',cover),('ReelWage10','최저임금 10년 릴스 본문','릴스 · 최저임금 10년 변화 본문',body)]):
    fn = name + '.dc.html'
    (P/fn).write_text(re.sub(r'<title>.*?</title>', f'<title>{title}</title>', HEAD) + b + '\n' + TAIL, encoding='utf-8')
    cv['boards'][fn] = {"x": i*1160, "y": 9120, "w": 1080, "h": 1920, "title": btitle}
    if fn not in cv['order']: cv['order'].append(fn)
(P/'canvas.json').write_text(json.dumps(cv, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print(round(6470*209), 10700/6470)
