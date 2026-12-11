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

# 12:15 B 자가진단형 — 월세 세액공제 (흰색)
b = scene('white', '월세 세액공제 3초 체크',
    f'월세 사는 직장인,<br>4개 다 해당되면<br>{hl("최대 17%", "#1B64DA")} 돌려받아요',
    [('12월 31일 기준 무주택 세대주', '세대주가 안 받으면 세대원도 가능'),
     ('총급여 8,000만 원 이하', '5,500만 원 이하면 17%, 그 위는 15%'),
     ('85㎡ 이하 또는 기준시가 4억 원 이하', '오피스텔·고시원도 해당'),
     ('계약서 주소 = 전입신고 주소', '집주인 동의·확정일자는 필요 없어요')],
    '출처 소득세법·복지로 월세 세액공제 안내 · 2026년 귀속 기준 · 연 1,000만 원 한도',
    '📌 저장해 두고<br>연말정산 때 꺼내 보세요', kind='check')

# 19:00 A 전달형 — 2027년 출산 (파랑)
a = scene('blue', '곧 엄마·아빠 되는 친구에게',
    f'내년에 아기 낳으면<br>{hl("최대 2,000만 원")}<br>달라지는 것 4가지',
    [('아이맞이지원금 (현금)', '출생 순위·지역 따라 1,000만~최대 2,000만 원'),
     ('아동기본수당 월 20만 원', '우대지역 30만 원 · 13세 미만까지 단계 확대'),
     ('국민연금 출산 크레딧', '2026년생부터 첫째도 가입 기간 12개월 인정'),
     ('신청 안 해도 지급', '자격 확인되면 출생한 달부터')],
    '출처 보건복지부 2027년 예산(2026.12.2. 국회 확정)·국민연금법·신청주의 개선 6법 · 2027.1.1. 이후 출생아',
    '✈️ 곧 엄마·아빠 되는 친구에게<br>지금 보내 주세요', kind='num')

# 21:20 C 몰랐던 사실형 — 생애 첫 연금보험료 (네이비)
c = scene('navy', '재테크 부모들만 알던 연금 꿀팁',
    f'18살 국민연금<br>첫 보험료,<br>{hl("내년부터 나라가")} 내줘요',
    [('2009년생부터 대상', '2027년 1월 1일 시행'),
     ('첫 1개월 보험료 전액 지원', '2027년 기준 약 4만 1천 원'),
     ('소득·납부 이력 없어도 돼요', '이미 냈다면 가입 기간 1개월 추가'),
     ('18세 생일 3개월 전부터 신청', "27세 생일 전까지 · '내 곁에 국민연금' 앱")],
    '출처 보건복지부·국민연금공단 생애 첫 연금보험료 지원 안내 · 국민연금법 개정(2026.4.23. 본회의 통과)',
    '📌 2009년생 동생이 있다면<br>저장해 두세요', kind='num')

boards = [('ReelRent','12/12 릴스 · 월세 세액공제 체크 (B)',b),('ReelBaby2027','12/12 릴스 · 2027 출산 4가지 (A)',a),('ReelFirstPension','12/12 릴스 · 생애 첫 연금보험료 (C)',c)]
cv = json.loads((P/'canvas.json').read_text(encoding='utf-8'))
for i,(name,title,body) in enumerate(boards):
    fn=name+'.dc.html'
    head=re.sub(r'<title>.*?</title>', f'<title>{title}</title>', RHEAD)
    (P/fn).write_text(head+body+'\n'+RTAIL, encoding='utf-8')
    cv['boards'][fn]={"x":i*1160,"y":31120,"w":1080,"h":1920,"title":title}
    if fn not in cv['order']: cv['order'].append(fn)
(P/'canvas.json').write_text(json.dumps(cv, ensure_ascii=False, separators=(',',':')), encoding='utf-8')
print('ok')
