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

# B 자가진단형 — 체크리스트
def check(title, sub):
    return f'''<div style="background: #FFFFFF; border-radius: 28px; padding: 30px 34px; display: flex; gap: 28px; align-items: center">
<div style="flex: none; width: 64px; height: 64px; border-radius: 16px; border: 6px solid #1B64DA; box-sizing: border-box"></div>
<div style="display: flex; flex-direction: column; gap: 8px"><div style="font-size: 42px; font-weight: 900; line-height: 1.25">{title}</div><div style="font-size: 30px; line-height: 1.4; color: #1B64DA; font-weight: 700">{sub}</div></div></div>'''
b_cover = cover('연말정산 3초 체크', '하나라도<br>해당되면<br>환급 더 받아요', '20·30대 직장인이라면 저장', '#FFFFFF', '#16202E', '#1B64DA', '#FFFFFF', '#16202E', '#FFFFFF')
b_body = f'''{RW}
{chip('연말정산 체크리스트')}
<h1 style="margin: 24px 0 0; font-size: 68px; line-height: 1.2; font-weight: 900; letter-spacing: -1px">내가 해당되는지<br>체크해 보세요</h1>
<div style="margin-top: 40px; display: flex; flex-direction: column; gap: 22px">
{check('34세 이하 + 중소기업 재직', '소득세 90% 감면 · 5년, 회사에 감면 신청서 제출')}
{check('월세 사는 무주택 직장인', '월세 세액공제 · 오피스텔·고시원도 대상')}
{check('전세대출 원리금 갚는 중', '주택임차자금 원리금 상환액 소득공제')}
{check('연금저축·IRP 넣을 여유', '12월 31일 입금분까지 최대 16.5% 세액공제')}
</div>
<div style="margin-top: 32px; background: #DCE8FF; border-radius: 24px; padding: 24px 32px; font-size: 30px; line-height: 1.45; font-weight: 700">2026년 귀속 연말정산은 2027년 1~2월에 해요.<br>서류는 지금부터 챙겨 두면 편해요.</div>
<div style="margin-top: 20px; font-size: 24px; color: #4E5968">출처 국세청 연말정산 안내 · 소득세법 · 조세특례제한법 · 기준일 2026.12.8.</div>
</div>'''

# A 전달형 — 비교
a_cover = rcover('결혼 앞둔 친구에게', '혼인신고<br>올해 할까<br>내년 할까', '둘 다 1인 50만 원, 조건이 달라요')
a_body = cmpbody('혼인신고 날짜', '언제 하느냐에 따라<br>받는 방식이 달라요', ('올해 12/31까지', '내년 1/1부터'),
    [('받는 것', '혼인 세액공제', '혼인지원금 (현금)'),
     ('금액', '1인 50만 원', '1인 50만 원'),
     ('조건', '낼 세금이 있어야', '소득 상관없이'),
     ('받는 때', '2027년 초 연말정산', '2027년 하반기부터')],
    '둘 다 생애 1번, 혼인신고일이 기준이에요.<br>낼 세금이 50만 원보다 적으면 공제도 그만큼만 돼요.',
    '출처 조세특례제한법 제92조 · 성평등가족부 2027년 예산(2026.12.2. 국회 확정)')

# C 몰랐던 사실형 — 큰 숫자
c_cover = cover('군필이라면', '35살 넘어도<br>청년미래적금<br>될 수 있어요', '병역 기간 최대 6년 빼고 계산', '#16202E', '#FFFFFF', '#FFFFFF', '#16202E', '#1B64DA', '#FFFFFF')
c_body = f'''{RW}
{chip('아는 사람 거의 없는 조건')}
<h1 style="margin: 24px 0 0; font-size: 68px; line-height: 1.2; font-weight: 900; letter-spacing: -1px">가입 나이 만 19~34세,<br>그런데 군필은</h1>
<div style="margin-top: 36px; background: #1B64DA; color: #FFFFFF; border-radius: 32px; padding: 40px; text-align: center">
<div style="font-size: 40px; font-weight: 700">병역 기간을 나이에서</div>
<div style="font-size: 150px; font-weight: 900; line-height: 1.1">최대 6년</div>
<div style="font-size: 40px; font-weight: 700">빼고 계산해요</div></div>
<div style="margin-top: 28px; background: #FFFFFF; border-radius: 28px; padding: 30px 36px; display: flex; flex-direction: column; gap: 14px; font-size: 36px; line-height: 1.4">
<div><b>예)</b> 지금 만 36세 + 군 복무 2년</div><div style="color: #1B64DA; font-weight: 900">→ 만 34세로 보고 심사</div></div>
<div style="margin-top: 28px; background: #DCE8FF; border-radius: 24px; padding: 24px 32px; font-size: 30px; line-height: 1.45; font-weight: 700">다음(3차) 모집 일정은 아직 미정이에요.<br>소득·가구 요건은 따로 충족해야 해요.</div>
<div style="margin-top: 20px; font-size: 24px; color: #4E5968">출처 금융위원회 청년미래적금 안내(2026.4.·9.) · 기준일 2026.12.8.</div>
</div>'''

boards = [('ReelTaxCheckCover','릴스 · 연말정산 체크 표지',b_cover),('ReelTaxCheckBody','릴스 · 연말정산 체크 본문',b_body),
 ('ReelMarryCover','릴스 · 혼인신고 시기 표지',a_cover),('ReelMarryBody','릴스 · 혼인신고 시기 본문',a_body),
 ('ReelArmyCover','릴스 · 군필 청년미래적금 표지',c_cover),('ReelArmyBody','릴스 · 군필 청년미래적금 본문',c_body)]
cv = json.loads((P/'canvas.json').read_text(encoding='utf-8'))
for i,(name,title,body) in enumerate(boards):
    fn=name+'.dc.html'
    head=re.sub(r'<title>.*?</title>', f'<title>{title}</title>', RHEAD)
    (P/fn).write_text(head+body+'\n'+RTAIL, encoding='utf-8')
    cv['boards'][fn]={"x":i*1160,"y":25120,"w":1080,"h":1920,"title":'12/9 '+title}
    if fn not in cv['order']: cv['order'].append(fn)
(P/'canvas.json').write_text(json.dumps(cv, ensure_ascii=False, separators=(',',':')), encoding='utf-8')
print('ok')
