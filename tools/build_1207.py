import json, re, pathlib
exec(pathlib.Path('/home/claude/chaenggim/tools/_lib1206.py').read_text(encoding='utf-8'))

def item(n, tag, title, lines, note, tot=6):
    li = ''.join(f'<div style="display: flex; gap: 18px; font-size: 36px; line-height: 1.45"><div style="color: #1B64DA; font-weight: 900">✓</div><div>{l}</div></div>' for l in lines)
    return f'''{CW}
{top(tag, n+1, tot)}
<div style="margin-top: 44px; width: 96px; height: 96px; border-radius: 50%; background: #1B64DA; color: #FFFFFF; font-size: 56px; font-weight: 900; display: flex; align-items: center; justify-content: center">{n}</div>
<h2 style="margin: 28px 0 0; font-size: 72px; line-height: 1.22; font-weight: 900; letter-spacing: -1px">{title}</h2>
<div style="margin-top: 36px; background: #FFFFFF; border-radius: 28px; padding: 34px 40px; display: flex; flex-direction: column; gap: 18px">{li}</div>
<div style="margin-top: 24px; background: #DCE8FF; border-radius: 24px; padding: 24px 36px; font-size: 30px; line-height: 1.45; font-weight: 700">{note}</div>
{FOOT}
</div>'''

# ---------- carousel: 연금저축·IRP ----------
p1 = f'''{CW}
<div style="display: flex; justify-content: space-between; align-items: center">
<div style="border: 4px solid #1B64DA; color: #1B64DA; border-radius: 999px; padding: 14px 32px; font-size: 34px; font-weight: 700">직장인 연말 체크</div>
<div style="background: #16202E; color: #FFFFFF; border-radius: 24px; padding: 14px 36px; font-size: 40px; font-weight: 900">D-24</div></div>
<div style="margin-top: 80px; display: flex; flex-direction: column; gap: 28px">
<h1 style="margin: 0; font-size: 96px; line-height: 1.22; font-weight: 900; letter-spacing: -2px">12월 31일 지나면<br>못 돌려받는 세금<br>최대 148만 원</h1>
<p style="margin: 0; font-size: 40px; line-height: 1.5; color: #4E5968">연금저축 · IRP 세액공제 4가지</p></div>
<div style="margin-top: auto; display: flex; justify-content: space-between; align-items: flex-end">
<div style="display: flex; flex-direction: column; gap: 20px"><div style="font-size: 36px; font-weight: 700; color: #1B64DA">밀어서 확인 →</div><div style="font-size: 34px; font-weight: 900">챙김24</div></div>
<div style="width: 340px; height: 340px; border-radius: 50%; background: url(LOGO) center/cover"></div></div>
</div>'''
p2 = item(1, '한도', '연금저축 + IRP<br>합쳐서 900만 원', ['연금저축은 연 600만 원까지 공제', 'IRP를 더하면 합산 900만 원까지', 'IRP 하나로 900만 원을 채워도 돼요'], '1년에 1,800만 원까지 넣을 수 있지만<br>세액공제는 900만 원까지예요')
p3 = item(2, '공제율', '연봉 5,500만 원이<br>기준선이에요', ['총급여 5,500만 원 이하 → 16.5%', '총급여 5,500만 원 초과 → 13.2%', '지방소득세를 포함한 비율이에요'], '900만 원을 채우면<br>16.5%는 148만 5천 원, 13.2%는 118만 8천 원')
p4 = item(3, '마감', '12월 31일까지<br>입금이 끝나야 해요', ['이체 신청일이 아니라 입금 완료일 기준', '마지막 날 밤 이체는 다음 해로 넘어갈 수 있어요', '금융회사마다 마감 시각이 달라요'], '여유 있게 12월 20일 전후로 넣어 두세요')
p5 = item(4, '주의', '중간에 빼면<br>세금을 다시 내요', ['공제받은 돈을 연금 외로 찾으면 기타소득세 16.5%', '낼 소득세가 없으면 공제 효과도 없어요', '프리랜서·사업자는 5월 종합소득세 때 반영'], '노후 자금으로 묶어 둘 돈만 넣으세요')
p6 = f'''{CW}
{top('정리·출처', 6, 6)}
<h2 style="margin: 48px 0 0; font-size: 72px; line-height: 1.25; font-weight: 900; letter-spacing: -1px">저장해 두고<br>12월 안에 확인하세요</h2>
<div style="margin-top: 40px; background: #FFFFFF; border-radius: 28px; padding: 36px 40px; display: flex; flex-direction: column; gap: 16px; font-size: 36px; font-weight: 700">
<div>① 한도: 연금저축 600 + IRP 합산 900만 원</div><div>② 공제율: 16.5% 또는 13.2%</div><div>③ 마감: 12월 31일 입금 완료분</div><div>④ 중도 인출 시 기타소득세</div></div>
<div style="margin-top: 28px; background: #FFFFFF; border-radius: 28px; padding: 32px 40px; display: flex; flex-direction: column; gap: 14px; font-size: 30px; line-height: 1.45">
<div><b style="color: #1B64DA">근거</b> 소득세법 제59조의3 · 금융감독원·국세청 안내</div>
<div><b style="color: #1B64DA">확인 기준일</b> 2026.12.6 · 2026년 귀속 연말정산 기준</div></div>
<div style="margin-top: auto; display: flex; flex-direction: column; gap: 10px"><div style="font-size: 36px; font-weight: 700; color: #1B64DA">투자 권유가 아닌 제도 안내예요</div><div style="font-size: 34px; font-weight: 900">챙김24</div><div style="font-size: 28px; color: #4E5968">개인이 운영하는 비공식 정보 계정입니다</div></div>
</div>'''

# ---------- reels ----------
def cmpbody(tagline, h1, heads, rows, note, src):
    return f'''{RW}
{chip(tagline)}
<h1 style="margin: 24px 0 0; font-size: 68px; line-height: 1.2; font-weight: 900; letter-spacing: -1px">{h1}</h1>
<div style="margin-top: 40px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 32px"><div style="text-align: center; font-size: 46px; font-weight: 900">{heads[0]}</div><div style="text-align: center; font-size: 46px; font-weight: 900; color: #1B64DA">{heads[1]}</div></div>
<div style="margin-top: 24px; display: flex; flex-direction: column; gap: 26px">{''.join(crow(*r) for r in rows)}</div>
<div style="margin-top: 32px; background: #DCE8FF; border-radius: 24px; padding: 24px 32px; font-size: 30px; line-height: 1.45; font-weight: 700">{note}</div>
<div style="margin-top: 20px; font-size: 24px; color: #4E5968">{src}</div>
</div>'''

a_cover = rcover('국회 예산 통과', '내년 1월생부터<br>아동수당<br>월 20만 원', '태어나면 최대 2,000만 원')
a_body = cmpbody('2027년 확정', '아동수당,<br>지금과 내년 비교', ('지금', '2027년생부터'),
    [('매달 받는 돈', '아동수당<br>월 10만 원', '아동기본수당<br>월 20만 · 우대지역 30만'),
     ('받는 나이', '9세 미만', '13세 미만까지<br>2030년까지 단계 확대'),
     ('태어나면 한 번에', '첫만남이용권<br>부모급여', '아이맞이지원금<br>최대 2,000만 원')],
    '2027년 1월 1일 이후 출생아부터 적용돼요.<br>절반은 상품권 지급 · 0~1세 가정보육은 월 30만 원 추가',
    '출처 보건복지부 2027년 예산 확정 발표(2026.12.3.) · 아동수당법 개정 후 시행')
m_cover = rcover('2027년 확정', '복지 기준선<br>역대 최대<br>6.7% 올라요', '1인 가구 월 273만 원')
m_body = cmpbody('기준 중위소득', '80개 복지사업 기준,<br>올해와 내년 비교', ('2026년', '2027년'),
    [('1인 가구', '256만 4,238원', '273만 6,042원'),
     ('2인 가구', '419만 9,292원', '448만 645원'),
     ('4인 가구', '649만 4,738원', '692만 9,885원'),
     ('1인 생계급여 최대', '82만 556원', '87만 5,533원')],
    '2027년 1월 1일부터 적용돼요.<br>생계 32% · 의료 40% · 주거 48% · 교육 50% 기준은 그대로.',
    '출처 보건복지부 중앙생활보장위원회 의결(2026.7.28.)')

boards = [('Irp1Cover','연금저축·IRP 1 표지',p1,'c'),('Irp2Limit','연금저축·IRP 2 한도',p2,'c'),('Irp3Rate','연금저축·IRP 3 공제율',p3,'c'),
 ('Irp4Due','연금저축·IRP 4 마감',p4,'c'),('Irp5Warn','연금저축·IRP 5 주의',p5,'c'),('Irp6Close','연금저축·IRP 6 정리',p6,'c'),
 ('ReelChildCover','릴스 · 아동기본수당 표지',a_cover,'r'),('ReelChildBody','릴스 · 아동기본수당 본문',a_body,'r'),
 ('ReelMedianCover','릴스 · 기준중위소득 표지',m_cover,'r'),('ReelMedianBody','릴스 · 기준중위소득 본문',m_body,'r')]
cv = json.loads((P/'canvas.json').read_text(encoding='utf-8'))
ci=ri=0
for name,title,body,kind in boards:
    fn=name+'.dc.html'
    head=re.sub(r'<title>.*?</title>', f'<title>{title}</title>', RHEAD)
    (P/fn).write_text(head+body+'\n'+(CTAIL if kind=='c' else RTAIL), encoding='utf-8')
    if kind=='c': cv['boards'][fn]={"x":ci*1160,"y":18160,"w":1080,"h":1350,"title":'12/7 캐러셀 · '+title}; ci+=1
    else: cv['boards'][fn]={"x":ri*1160,"y":19640,"w":1080,"h":1920,"title":'12/7 '+title}; ri+=1
    if fn not in cv['order']: cv['order'].append(fn)
(P/'canvas.json').write_text(json.dumps(cv, ensure_ascii=False, separators=(',',':')), encoding='utf-8')
print('ok')
