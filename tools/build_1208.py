import json, re, pathlib
exec(pathlib.Path('/home/claude/chaenggim/tools/_lib1206.py').read_text(encoding='utf-8'))
src7 = pathlib.Path('/home/claude/chaenggim/tools/build_1207.py').read_text(encoding='utf-8')
exec(src7[src7.index('def item('):src7.index('# ---------- carousel')])
exec(src7[src7.index('def cmpbody('):src7.index("a_cover =")])

def pair(a, b):
    return f'''<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 32px; width: 100%">
<div style="background: #FFFFFF; border-radius: 24px; padding: 26px 12px; text-align: center; font-size: 42px; font-weight: 900; line-height: 1.3">{a}</div>
<div style="background: #1B64DA; color: #FFFFFF; border-radius: 24px; padding: 26px 12px; text-align: center; font-size: 42px; font-weight: 900; line-height: 1.3">{b}</div></div>'''
def tblbody(tagline, h1, heads, rows, note, src):
    return f'''{RW}
{chip(tagline)}
<h1 style="margin: 24px 0 0; font-size: 68px; line-height: 1.2; font-weight: 900; letter-spacing: -1px">{h1}</h1>
<div style="margin-top: 40px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 32px"><div style="text-align: center; font-size: 46px; font-weight: 900">{heads[0]}</div><div style="text-align: center; font-size: 46px; font-weight: 900; color: #1B64DA">{heads[1]}</div></div>
<div style="margin-top: 24px; display: flex; flex-direction: column; gap: 22px">{''.join(pair(*r) for r in rows)}</div>
<div style="margin-top: 32px; background: #DCE8FF; border-radius: 24px; padding: 24px 32px; font-size: 30px; line-height: 1.45; font-weight: 700">{note}</div>
<div style="margin-top: 20px; font-size: 24px; color: #4E5968">{src}</div>
</div>'''

# ---------- carousel: 에너지바우처 ----------
e1 = f'''{CW}
<div style="display: flex; justify-content: space-between; align-items: center">
<div style="border: 4px solid #1B64DA; color: #1B64DA; border-radius: 999px; padding: 14px 32px; font-size: 34px; font-weight: 700">부모님께 공유</div>
<div style="background: #16202E; color: #FFFFFF; border-radius: 24px; padding: 14px 36px; font-size: 40px; font-weight: 900">D-23 마감</div></div>
<div style="margin-top: 80px; display: flex; flex-direction: column; gap: 28px">
<h1 style="margin: 0; font-size: 96px; line-height: 1.22; font-weight: 900; letter-spacing: -2px">난방비 최대<br>70만 원, 신청은<br>12월 31일까지</h1>
<p style="margin: 0; font-size: 40px; line-height: 1.5; color: #4E5968">2026 에너지바우처 4가지 체크</p></div>
<div style="margin-top: auto; display: flex; justify-content: space-between; align-items: flex-end">
<div style="display: flex; flex-direction: column; gap: 20px"><div style="font-size: 36px; font-weight: 700; color: #1B64DA">밀어서 확인 →</div><div style="font-size: 34px; font-weight: 900">챙김24</div></div>
<div style="width: 340px; height: 340px; border-radius: 50%; background: url(LOGO) center/cover"></div></div>
</div>'''
e2 = item(1, '대상', '두 조건을<br>모두 갖춰야 해요', ['생계·의료·주거·교육급여 중 하나 이상 수급', '세대원 중 노인·영유아·장애인·임산부가 있음', '중증·희귀난치질환자, 한부모·다자녀 세대도 해당'], '노인은 1961년 12월 31일 이전 출생자 기준이에요')
e3 = item(2, '금액', '세대원 수별<br>1년 지원금', ['1인 세대 29만 5,200원', '2인 세대 40만 7,500원', '3인 53만 2,700원 · 4인 이상 70만 1,300원'], '여름·겨울 구분 없이 기간 안에 자유롭게 써요')
e4 = item(3, '신청', '주민센터나<br>복지로에서 신청', ['주소지 행정복지센터에 방문해 신청', '온라인은 복지로(bokjiro.go.kr)', '가족 대리 신청 가능: 위임장 + 대리인 신분증'], '요금 차감 방식은 최근 전기·가스·난방 고지서를 챙기세요')
e5 = item(4, '주의', '작년에 받았어도<br>확인하세요', ['주소나 세대원 수가 바뀌면 새로 신청해야 해요', '변동이 없으면 자격 유지 시 자동 신청돼요', '사용 기한은 2027년 5월 31일까지'], '문의 에너지바우처 고객센터 1600-3190')
e6 = f'''{CW}
{top('정리·출처', 6, 6)}
<h2 style="margin: 48px 0 0; font-size: 72px; line-height: 1.25; font-weight: 900; letter-spacing: -1px">부모님·조부모님께<br>꼭 공유해 주세요</h2>
<div style="margin-top: 40px; background: #FFFFFF; border-radius: 28px; padding: 36px 40px; display: flex; flex-direction: column; gap: 16px; font-size: 36px; font-weight: 700">
<div>① 수급 가구 + 노인·영유아 등 세대원</div><div>② 1인 29만 ~ 4인 이상 70만 원</div><div>③ 주민센터·복지로, 대리 신청 가능</div><div>④ 12월 31일까지 신청</div></div>
<div style="margin-top: 28px; background: #FFFFFF; border-radius: 28px; padding: 32px 40px; display: flex; flex-direction: column; gap: 14px; font-size: 30px; line-height: 1.45">
<div><b style="color: #1B64DA">출처</b> 기후에너지환경부·한국에너지공단 2026년 에너지바우처 안내, 복지로</div>
<div><b style="color: #1B64DA">확인 기준일</b> 2026.12.7</div></div>
<div style="margin-top: auto; display: flex; flex-direction: column; gap: 10px"><div style="font-size: 36px; font-weight: 700; color: #1B64DA">저장해 두고 공유해 주세요</div><div style="font-size: 34px; font-weight: 900">챙김24</div><div style="font-size: 28px; color: #4E5968">개인이 운영하는 비공식 정보 계정입니다</div></div>
</div>'''

# ---------- reels ----------
w_cover = rcover('2027년 확정', '내년 월급에서<br>국민연금<br>더 떼요', '건강보험료는 동결')
w_body = cmpbody('4대보험 요율', '월급 300만 원이면,<br>올해와 내년 비교', ('2026년', '2027년'),
    [('국민연금 요율', '9.5%', '10%'),
     ('국민연금 내 몫', '14만 2,500원', '15만 원'),
     ('건강보험 요율', '7.19%', '7.19% 동결'),
     ('건강보험 내 몫', '10만 7,850원', '10만 7,850원')],
    '회사와 반씩 나눠 내요 · 장기요양·고용보험은 제외.<br>국민연금은 2033년 13%까지 매년 0.5%p씩 올라요.',
    '출처 국민연금법(2025.3. 개정) · 복지부 건정심 의결(2026.9.8.)')
v_cover = rcover('12월 31일 마감', '부모님 댁<br>난방비<br>최대 70만 원', '2026 에너지바우처')
v_body = tblbody('에너지바우처', '세대원 수별<br>1년 지원금', ('세대원 수', '지원금'),
    [('1인 세대', '29만 5,200원'), ('2인 세대', '40만 7,500원'), ('3인 세대', '53만 2,700원'), ('4인 이상', '70만 1,300원')],
    '생계·의료·주거·교육급여 수급 + 노인·영유아 등 세대원<br>주민센터·복지로 신청 · 가족 대리 신청 가능',
    '출처 기후에너지환경부·한국에너지공단 · 사용 기한 2027.5.31.')

boards = [('En1Cover','에너지바우처 1 표지',e1,'c'),('En2Who','에너지바우처 2 대상',e2,'c'),('En3Amount','에너지바우처 3 금액',e3,'c'),
 ('En4Apply','에너지바우처 4 신청',e4,'c'),('En5Warn','에너지바우처 5 주의',e5,'c'),('En6Close','에너지바우처 6 정리',e6,'c'),
 ('ReelWageCover','릴스 · 2027 4대보험 표지',w_cover,'r'),('ReelWageBody','릴스 · 2027 4대보험 본문',w_body,'r'),
 ('ReelVoucherCover','릴스 · 에너지바우처 표지',v_cover,'r'),('ReelVoucherBody','릴스 · 에너지바우처 본문',v_body,'r')]
cv = json.loads((P/'canvas.json').read_text(encoding='utf-8'))
ci=ri=0
for name,title,body,kind in boards:
    fn=name+'.dc.html'
    head=re.sub(r'<title>.*?</title>', f'<title>{title}</title>', RHEAD)
    (P/fn).write_text(head+body+'\n'+(CTAIL if kind=='c' else RTAIL), encoding='utf-8')
    if kind=='c': cv['boards'][fn]={"x":ci*1160,"y":21640,"w":1080,"h":1350,"title":'12/8 캐러셀 · '+title}; ci+=1
    else: cv['boards'][fn]={"x":ri*1160,"y":23120,"w":1080,"h":1920,"title":'12/8 '+title}; ri+=1
    if fn not in cv['order']: cv['order'].append(fn)
(P/'canvas.json').write_text(json.dumps(cv, ensure_ascii=False, separators=(',',':')), encoding='utf-8')
print('ok')
