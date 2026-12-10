import json, re, pathlib
exec(pathlib.Path('/home/claude/chaenggim/tools/_lib1206.py').read_text(encoding='utf-8'))

THEMES = {
    'blue':  dict(bg='#1B64DA', fg='#FFFFFF', sub='#DCE8FF', card='#FFFFFF', cardfg='#16202E', acc='#1B64DA', chipbg='#16202E', chipfg='#FFFFFF', end='#16202E', endfg='#FFFFFF'),
    'navy':  dict(bg='#16202E', fg='#FFFFFF', sub='#B8C4D6', card='#FFFFFF', cardfg='#16202E', acc='#1B64DA', chipbg='#1B64DA', chipfg='#FFFFFF', end='#1B64DA', endfg='#FFFFFF'),
    'white': dict(bg='#FFFFFF', fg='#16202E', sub='#4E5968', card='#EAF2FF', cardfg='#16202E', acc='#1B64DA', chipbg='#1B64DA', chipfg='#FFFFFF', end='#1B64DA', endfg='#FFFFFF'),
}

def scene(theme, tag, hook, items, src, endcard, kind='check'):
    t = THEMES[theme]
    rows = []
    for i, (title, sub) in enumerate(items, 1):
        if kind == 'check':
            mark = f'<div style="flex: none; width: 60px; height: 60px; border-radius: 16px; border: 6px solid {t["acc"]}; box-sizing: border-box"></div>'
        else:
            mark = f'<div style="flex: none; width: 60px; height: 60px; border-radius: 50%; background: {t["acc"]}; color: #FFFFFF; font-size: 34px; font-weight: 900; display: flex; align-items: center; justify-content: center">{i}</div>'
        rows.append(f'''<div data-step="{i}" style="background: {t["card"]}; color: {t["cardfg"]}; border-radius: 28px; padding: 28px 32px; display: flex; gap: 26px; align-items: center">{mark}
<div style="display: flex; flex-direction: column; gap: 6px"><div style="font-size: 40px; font-weight: 900; line-height: 1.25">{title}</div><div style="font-size: 29px; line-height: 1.4; color: {t["acc"]}; font-weight: 700">{sub}</div></div></div>''')
    n = len(items)
    return f'''<div style="width: 1080px; height: 1920px; box-sizing: border-box; padding: 250px 80px 400px; background: {t["bg"]}; color: {t["fg"]}; {F}; display: flex; flex-direction: column; position: relative">
<div data-step="0" style="display: flex; align-items: center; gap: 20px"><div style="background: {t["chipbg"]}; color: {t["chipfg"]}; border-radius: 999px; padding: 10px 28px; font-size: 32px; font-weight: 900">챙김24</div><div style="font-size: 32px; font-weight: 700; color: {t["sub"]}">{tag}</div></div>
<h1 data-step="0" style="margin: 28px 0 0; font-size: 80px; line-height: 1.22; font-weight: 900; letter-spacing: -2px">{hook}</h1>
<div style="margin-top: 40px; display: flex; flex-direction: column; gap: 20px">{''.join(rows)}</div>
<div data-step="{n}" style="margin-top: 24px; font-size: 24px; color: {t["sub"]}">{src}</div>
<div data-end="1" style="display: none; position: absolute; inset: 0; background: rgba(10,16,28,0.62)"><div style="position: absolute; left: 80px; right: 80px; top: 760px; background: {t["end"]}; color: {t["endfg"]}; border-radius: 36px; padding: 56px 40px; text-align: center; font-size: 58px; font-weight: 900; line-height: 1.35; box-shadow: 0 16px 48px rgba(0,0,0,0.35)">{endcard}</div></div>
</div>'''

def hl(s, color='#FFD43B'):
    return f'<span style="color: {color}">{s}</span>'

# 12:15 A 전달형 — 국가장학금 (파랑)
a = scene('blue', '대학생 동생에게 보내 주세요',
    f'국가장학금 1차<br>{hl("1월 7일 18시")} 마감,<br>놓치면 2차뿐이에요',
    [('신청만 하면 끝이 아니에요', '가구원 정보제공 동의·서류 확인까지 끝내야 심사'),
     ('재학생은 1차가 원칙', '2차 신청은 재학 중 2번까지만 구제'),
     ('고3·재수생도 지금 신청', '2027년 입학 예정자도 1차 대상'),
     ('구간별 연간 최대', '가 600만 · 나 440만 · 다 360만 · 라 100만 원')],
    '출처 한국장학재단·교육부(2026.11.23.) · 2027년 1학기 기준 · Ⅰ유형',
    '✈️ 대학생 동생·친구에게<br>지금 보내 주세요', kind='num')

# 19:00 C 몰랐던 사실형 — 지역가입자 국민연금 보험료 지원 (네이비)
c = scene('navy', '프리랜서·알바생은 몰랐던 사실',
    f'국민연금 보험료,<br>{hl("절반")}을 나라가<br>내줄 수 있어요',
    [('월 소득 80만 원 미만 지역가입자', '2026년부터 납부 재개 여부와 상관없이'),
     ('보험료 50% 지원', '월 최대 3만 7,950원'),
     ('생애 최대 12개월', '재산·종합소득 기준은 따로 충족해야 해요'),
     ('신청은 앱으로도 돼요', "'내 곁에 국민연금' 앱 · 공단 누리집 · 지사")],
    '출처 보건복지부·국민연금공단 저소득 지역가입자 보험료 지원 안내 · 기준일 2026.12.10.',
    '📌 저장해 두고<br>필요할 때 꺼내 보세요', kind='num')

# 21:20 B 자가진단형 — 12/31 마감 체크리스트 (흰색)
b = scene('white', '12월 31일 마감 체크리스트',
    f'연말정산 전에<br>{hl("12월 31일", "#1B64DA")}까지<br>해야 하는 것',
    [('연금저축·IRP 납입', '입금 완료분까지 최대 16.5% 세액공제'),
     ('고향사랑기부', '10만 원까지 전액 · 10~20만 원 44% 공제'),
     ('혼인신고 (결혼 예정이라면)', '올해 신고분까지 1인 50만 원 세액공제'),
     ('에너지바우처 신청 (수급 가구)', '세대원 수별 29만~70만 원')],
    '출처 소득세법·조세특례제한법, 행정안전부 고향사랑기부제, 기후에너지환경부 · 기준일 2026.12.10.',
    '📌 저장해 두고<br>하나씩 체크하세요', kind='check')

boards = [('ReelScholar2','12/11 릴스 · 국가장학금 1차 마감 (A)',a),('ReelFreelancer','12/11 릴스 · 지역가입자 연금 지원 (C)',c),('ReelDec31','12/11 릴스 · 12/31 마감 체크 (B)',b)]
cv = json.loads((P/'canvas.json').read_text(encoding='utf-8'))
for i,(name,title,body) in enumerate(boards):
    fn=name+'.dc.html'
    head=re.sub(r'<title>.*?</title>', f'<title>{title}</title>', RHEAD)
    (P/fn).write_text(head+body+'\n'+RTAIL, encoding='utf-8')
    cv['boards'][fn]={"x":i*1160,"y":29120,"w":1080,"h":1920,"title":title}
    if fn not in cv['order']: cv['order'].append(fn)
(P/'canvas.json').write_text(json.dumps(cv, ensure_ascii=False, separators=(',',':')), encoding='utf-8')
print('ok')
