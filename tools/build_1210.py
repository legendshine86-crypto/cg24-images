import json, re, pathlib
exec(pathlib.Path('/home/claude/chaenggim/tools/_lib1206.py').read_text(encoding='utf-8'))
src7 = pathlib.Path('/home/claude/chaenggim/tools/build_1207.py').read_text(encoding='utf-8')
exec(src7[src7.index('def cmpbody('):src7.index("a_cover =")])

def cover(badge, h1, sub, bg, fg, badge_bg, badge_fg, pill_bg, pill_fg):
    return f'''<div style="width: 1080px; height: 1920px; box-sizing: border-box; padding: 96px; background: {bg}; color: {fg}; {F}; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 56px; text-align: center">
<div style="background: {badge_bg}; color: {badge_fg}; border-radius: 24px; padding: 14px 40px; font-size: 52px; font-weight: 900">{badge}</div>
<h1 style="margin: 0; font-size: 108px; line-height: 1.3; font-weight: 900; letter-spacing: -2px">{h1}</h1>
<div style="font-size: 46px; font-weight: 700; opacity: 0.92">{sub}</div>
<div style="background: {pill_bg}; color: {pill_fg}; border-radius: 999px; padding: 14px 40px; font-size: 40px; font-weight: 900">챙김24</div></div>'''

def check(title, sub):
    return f'''<div style="background: #FFFFFF; border-radius: 28px; padding: 30px 34px; display: flex; gap: 28px; align-items: center">
<div style="flex: none; width: 64px; height: 64px; border-radius: 16px; border: 6px solid #1B64DA; box-sizing: border-box"></div>
<div style="display: flex; flex-direction: column; gap: 8px"><div style="font-size: 42px; font-weight: 900; line-height: 1.25">{title}</div><div style="font-size: 30px; line-height: 1.4; color: #1B64DA; font-weight: 700">{sub}</div></div></div>'''

def cbody(tag, h1, big1, big2, big3, lines, note, src):
    li=''.join(f'<div style="display: flex; gap: 18px"><div style="color: #1B64DA; font-weight: 900">✓</div><div>{l}</div></div>' for l in lines)
    return f'''{RW}
{chip(tag)}
<h1 style="margin: 24px 0 0; font-size: 68px; line-height: 1.2; font-weight: 900; letter-spacing: -1px">{h1}</h1>
<div style="margin-top: 36px; background: #1B64DA; color: #FFFFFF; border-radius: 32px; padding: 36px; text-align: center">
<div style="font-size: 40px; font-weight: 700">{big1}</div>
<div style="font-size: 104px; font-weight: 900; line-height: 1.15">{big2}</div>
<div style="font-size: 40px; font-weight: 700">{big3}</div></div>
<div style="margin-top: 28px; background: #FFFFFF; border-radius: 28px; padding: 30px 36px; display: flex; flex-direction: column; gap: 14px; font-size: 34px; line-height: 1.4">{li}</div>
<div style="margin-top: 28px; background: #DCE8FF; border-radius: 24px; padding: 24px 32px; font-size: 30px; line-height: 1.45; font-weight: 700">{note}</div>
<div style="margin-top: 20px; font-size: 24px; color: #4E5968">{src}</div>
</div>'''

# C 몰랐던 사실형 (12:15)
c_cover = cover('이거 아셨어요?', '아기 낳으면<br>아동수당<br>신청 안 해도 돼요', '나라가 먼저 확인해서 지급', '#16202E', '#FFFFFF', '#FFFFFF', '#16202E', '#1B64DA', '#FFFFFF')
c_body = cbody('복지급여 신청주의 개선', '신청 안 해도<br>받는 시대가 와요', '자격이 확인되면', '신청한 걸로', '보고 지급해요',
  ['대상: 아동수당·부모급여·첫만남이용권', '아동수당은 신청한 달이 아니라 출생한 달부터', '첫만남이용권 지급은 재량에서 의무로'],
  '법 공포 3개월 뒤부터 시행, 시스템은 정비 중이에요.<br>출생신고는 꼭 해야 해요.',
  '출처 보건복지부 사회보장급여법·아동수당법 등 개정안 국회 본회의 통과(2026.10.1.)')

# B 자가진단형 (19:00)
b_cover = cover('3초 체크', '하나라도<br>해당되면<br>숨은 돈 있어요', '잠자는 내 돈 찾기', '#FFFFFF', '#16202E', '#1B64DA', '#FFFFFF', '#16202E', '#FFFFFF')
b_body = f'''{RW}
{chip('숨은 금융자산 체크리스트')}
<h1 style="margin: 24px 0 0; font-size: 68px; line-height: 1.2; font-weight: 900; letter-spacing: -1px">내 얘기인지<br>체크해 보세요</h1>
<div style="margin-top: 40px; display: flex; flex-direction: column; gap: 22px">
{check('안 쓰는 통장이 있다', '잠자는 예·적금 계좌 잔액')}
{check('카드포인트 확인 안 해 봤다', '작년에 찾아간 돈 1위 · 6,309억 원')}
{check('예전에 보험 들었던 적 있다', '안 찾아간 보험금')}
{check('주식 계좌 만들고 방치했다', '휴면 증권계좌 예탁금')}
</div>
<div style="margin-top: 32px; background: #DCE8FF; border-radius: 24px; padding: 24px 32px; font-size: 30px; line-height: 1.45; font-weight: 700">조회는 fine.fss.or.kr 또는 어카운트인포 앱.<br>작년 캠페인 때 1조 6,329억 원이 주인을 찾았어요.</div>
<div style="margin-top: 20px; font-size: 24px; color: #4E5968">출처 금융위원회 숨은 금융자산 찾아주기 결과(2026.2.11.)</div>
</div>'''

# A 전달형 (21:20)
a_cover = rcover('군대 간 친구에게', '내년 제대자부터<br>복무 기간 전부<br>국민연금 인정', '육군 18개월, 월 3만 8천 원 ↑')
a_body = cmpbody('군복무 크레딧', '제대 시기에 따라<br>연금이 달라져요', ('올해 제대', '내년 제대부터'),
    [('국민연금 인정 기간', '최대 12개월', '복무 기간 전체'),
     ('육군 기준', '12개월', '18개월'),
     ('월 연금 늘어나는 효과', '2만 5,740원', '3만 8,620원'),
     ('6개월 미만 복무', '인정 안 됨', '인정')],
    '해군 20개월, 공군·사회복무요원 21개월까지 인정돼요.<br>노령연금 받을 때 가입 기간에 더해져요.',
    '출처 보건복지부 국민연금법 개정안 국회 본회의 통과(2026.10.1.) · 2027.1.1. 시행')

boards = [('ReelAutoCover','릴스 · 신청 없는 아동수당 표지',c_cover),('ReelAutoBody','릴스 · 신청 없는 아동수당 본문',c_body),
 ('ReelHiddenCover','릴스 · 숨은 돈 체크 표지',b_cover),('ReelHiddenBody','릴스 · 숨은 돈 체크 본문',b_body),
 ('ReelCreditCover','릴스 · 군복무 크레딧 표지',a_cover),('ReelCreditBody','릴스 · 군복무 크레딧 본문',a_body)]
cv = json.loads((P/'canvas.json').read_text(encoding='utf-8'))
for i,(name,title,body) in enumerate(boards):
    fn=name+'.dc.html'
    head=re.sub(r'<title>.*?</title>', f'<title>{title}</title>', RHEAD)
    (P/fn).write_text(head+body+'\n'+RTAIL, encoding='utf-8')
    cv['boards'][fn]={"x":i*1160,"y":27120,"w":1080,"h":1920,"title":'12/10 '+title}
    if fn not in cv['order']: cv['order'].append(fn)
(P/'canvas.json').write_text(json.dumps(cv, ensure_ascii=False, separators=(',',':')), encoding='utf-8')
print('ok')
