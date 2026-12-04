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
c1 = f'''{CW}
<div style="display: flex; justify-content: space-between; align-items: center">
<div style="border: 4px solid #1B64DA; color: #1B64DA; border-radius: 999px; padding: 14px 32px; font-size: 34px; font-weight: 700">사회초년생</div>
<div style="background: #16202E; color: #FFFFFF; border-radius: 24px; padding: 14px 36px; font-size: 40px; font-weight: 900">연말정산</div></div>
<div style="margin-top: 80px; display: flex; flex-direction: column; gap: 28px">
<h1 style="margin: 0; font-size: 100px; line-height: 1.22; font-weight: 900; letter-spacing: -2px">첫 연말정산,<br>이것 모르면<br>세금 더 냅니다</h1>
<p style="margin: 0; font-size: 40px; line-height: 1.5; color: #4E5968">입사 1~2년 차가 가장 많이 놓치는 4가지</p></div>
<div style="margin-top: auto; display: flex; justify-content: space-between; align-items: flex-end">
<div style="display: flex; flex-direction: column; gap: 20px"><div style="font-size: 36px; font-weight: 700; color: #1B64DA">밀어서 확인 →</div><div style="font-size: 34px; font-weight: 900">챙김24</div></div>
<div style="width: 340px; height: 340px; border-radius: 50%; background: url(LOGO) center/cover"></div></div>
</div>'''
c2 = big(1, '중소기업 다니면<br>소득세 90% 감면', ['만 15~34세 청년이 중소기업에 취업하면', '취업일부터 5년 동안 소득세의 90%를 감면', '회사에 감면 신청서를 내야 적용돼요'], '중소기업에 다니는 34세 이하')
c3 = big(2, '오피스텔·고시원<br>월세도 공제돼요', ['주거용 오피스텔이나 고시원에 살며', '월세를 내는 근로자도 세액공제 대상', '임대차계약서와 이체 내역을 챙겨 두세요'], '자취하는 무주택 직장인')
c4 = big(3, '전세대출 갚는 중이면<br>원리금도 공제', ['금융기관에서 전세자금을 빌려 갚고 있다면', '원리금 상환액 공제를 받을 수 있어요', '다른 은행 대출로 갈아타도 계속 적용돼요'], '전세대출로 사는 무주택 직장인')
c5 = big(4, '이직했다면<br>감면 기간 확인', ['전 회사에서 감면을 받았다면', '그 회사 취업일부터 기간을 이어서 계산', '받은 적 없이 퇴사했다면 새 회사 취업일부터'], '1~2년 차에 이직한 청년')
c6 = f'''{CW}
{top('정리·출처', 6)}
<h2 style="margin: 48px 0 0; font-size: 72px; line-height: 1.25; font-weight: 900; letter-spacing: -1px">저장해 두고<br>연말정산 때 꺼내 보세요</h2>
<div style="margin-top: 40px; background: #FFFFFF; border-radius: 28px; padding: 36px 40px; display: flex; flex-direction: column; gap: 16px; font-size: 36px; font-weight: 700">
<div>① 중소기업 청년 소득세 90% 감면</div><div>② 오피스텔·고시원 월세 세액공제</div><div>③ 전세대출 원리금 상환액 공제</div><div>④ 이직해도 감면 기간 이어서 계산</div></div>
<div style="margin-top: 28px; background: #FFFFFF; border-radius: 28px; padding: 32px 40px; display: flex; flex-direction: column; gap: 14px; font-size: 30px; line-height: 1.45">
<div><b style="color: #1B64DA">출처</b> 국세청 연말정산 안내(대한민국 정책브리핑 2026.1.20.)</div>
<div><b style="color: #1B64DA">확인 기준일</b> 2026.12.4 · 공제율과 한도는 소득에 따라 달라 국세청 홈택스에서 확인하세요</div></div>
<div style="margin-top: auto; display: flex; flex-direction: column; gap: 10px"><div style="font-size: 36px; font-weight: 700; color: #1B64DA">입사 동기에게 공유해 주세요</div><div style="font-size: 34px; font-weight: 900">챙김24</div><div style="font-size: 28px; color: #4E5968">개인이 운영하는 비공식 정보 계정입니다</div></div>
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
p_cover = rcover('국회 예산 통과', '내년 청년문화패스<br>19~34세<br>누구나', '최대 15만 원, 체육까지')
p_body = f'''{RW}
{chip('2027년 확정')}
<h1 style="margin: 24px 0 0; font-size: 68px; line-height: 1.2; font-weight: 900; letter-spacing: -1px">청년문화패스,<br>올해와 내년 비교</h1>
<div style="margin-top: 40px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 32px"><div style="text-align: center; font-size: 50px; font-weight: 900">2026년</div><div style="text-align: center; font-size: 50px; font-weight: 900; color: #1B64DA">2027년</div></div>
<div style="margin-top: 24px; display: flex; flex-direction: column; gap: 26px">
{crow('대상', '19~20세', '19~34세 누구나')}
{crow('쓸 수 있는 곳', '공연·전시·영화·도서', '+ 체육')}
{crow('1인당 금액', '수도권 15만<br>비수도권 20만', '수도권 10만<br>비수도권 15만')}
</div>
<div style="margin-top: 32px; background: #DCE8FF; border-radius: 24px; padding: 24px 32px; font-size: 30px; line-height: 1.45; font-weight: 700">2027년 금액은 국비 기준이에요. 신청 일정은 아직 발표 전이에요.<br>올해 받은 포인트는 12월 31일에 사라져요.</div>
<div style="margin-top: 20px; font-size: 24px; color: #4E5968">출처 문화체육관광부 2027년 예산 확정 발표(2026.12.3.)</div>
</div>'''
def mrow(n, date, t, s):
    return f'''<div style="background: #FFFFFF; border-radius: 28px; padding: 30px 34px; display: flex; gap: 26px; align-items: flex-start">
<div style="width: 64px; height: 64px; border-radius: 50%; background: #1B64DA; color: #FFFFFF; font-size: 36px; font-weight: 900; display: flex; align-items: center; justify-content: center; flex-shrink: 0">{n}</div>
<div style="display: flex; flex-direction: column; gap: 8px"><div style="font-size: 30px; font-weight: 900; color: #E0484F">{date}</div><div style="font-size: 42px; font-weight: 900; line-height: 1.25">{t}</div><div style="font-size: 30px; line-height: 1.4; color: #4E5968">{s}</div></div></div>'''
m_cover = rcover('연말 체크', '연말에 놓치면<br>사라지는 돈<br>3가지', '20·30대라면 저장 필수')
m_body = f'''{RW}
{chip('마감 임박')}
<h1 style="margin: 24px 0 0; font-size: 68px; line-height: 1.2; font-weight: 900; letter-spacing: -1px">연말에 놓치면<br>사라지는 돈 3가지</h1>
<div style="margin-top: 40px; display: flex; flex-direction: column; gap: 22px">
{mrow(1, '12월 31일까지', '청년문화예술패스 포인트', '안 쓴 포인트는 내년으로 안 넘어가요. 취소도 12월 31일까지')}
{mrow(2, '12월 31일 혼인신고분까지', '혼인세액공제 1인 50만 원', '2024~2026년 혼인신고 부부가 대상, 생애 한 번')}
{mrow(3, '1월 7일 18시까지', '국가장학금 1차 신청', '가구원 동의는 1월 14일 18시까지. 재학생은 1차가 원칙')}
</div>
<div style="margin-top: 28px; font-size: 24px; color: #4E5968">출처 정책브리핑, 국세청·한국장학재단 안내 · 기준일 2026.12.4</div>
</div>'''
boards = [
 ('Tax1Cover','첫 연말정산 1 표지',c1,'c'),('Tax2Sme','첫 연말정산 2 중소기업 감면',c2,'c'),('Tax3Rent','첫 연말정산 3 월세',c3,'c'),('Tax4Jeonse','첫 연말정산 4 전세대출',c4,'c'),('Tax5Job','첫 연말정산 5 이직',c5,'c'),('Tax6Close','첫 연말정산 6 정리·출처',c6,'c'),
 ('ReelPassCover','릴스 · 청년문화패스 확정 표지',p_cover,'r'),('ReelPassBody','릴스 · 청년문화패스 확정 본문',p_body,'r'),
 ('ReelYearEndCover','릴스 · 연말 사라지는 돈 표지',m_cover,'r'),('ReelYearEndBody','릴스 · 연말 사라지는 돈 본문',m_body,'r')]
cv = json.loads((P/'canvas.json').read_text(encoding='utf-8'))
ci = ri = 0
for name, title, body, kind in boards:
    fn = name+'.dc.html'
    head = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', RHEAD)
    (P/fn).write_text(head + body + '\n' + (CTAIL if kind=='c' else RTAIL), encoding='utf-8')
    if kind=='c': cv['boards'][fn]={"x":ci*1160,"y":11160,"w":1080,"h":1350,"title":'12/5 캐러셀 · '+title}; ci+=1
    else: cv['boards'][fn]={"x":ri*1160,"y":12640,"w":1080,"h":1920,"title":'12/5 '+title}; ri+=1
    if fn not in cv['order']: cv['order'].append(fn)
(P/'canvas.json').write_text(json.dumps(cv, ensure_ascii=False, separators=(',',':')), encoding='utf-8')
print('ok')
