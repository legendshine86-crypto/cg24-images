import json, re, pathlib
exec(pathlib.Path('/home/claude/chaenggim/tools/_lib1206.py').read_text(encoding='utf-8'))
def item(n, tag, title, lines, note):
    li = ''.join(f'<div style="display: flex; gap: 18px; font-size: 36px; line-height: 1.45"><div style="color: #1B64DA; font-weight: 900">✓</div><div>{l}</div></div>' for l in lines)
    return f'''{CW}
{top(tag, n+1, 5)}
<div style="margin-top: 44px; width: 96px; height: 96px; border-radius: 50%; background: #1B64DA; color: #FFFFFF; font-size: 56px; font-weight: 900; display: flex; align-items: center; justify-content: center">{n}</div>
<h2 style="margin: 28px 0 0; font-size: 72px; line-height: 1.22; font-weight: 900; letter-spacing: -1px">{title}</h2>
<div style="margin-top: 36px; background: #FFFFFF; border-radius: 28px; padding: 34px 40px; display: flex; flex-direction: column; gap: 18px">{li}</div>
<div style="margin-top: 24px; background: #DCE8FF; border-radius: 24px; padding: 24px 36px; font-size: 30px; line-height: 1.45; font-weight: 700">{note}</div>
{FOOT}
</div>'''
k1 = f'''{CW}
<div style="display: flex; justify-content: space-between; align-items: center">
<div style="border: 4px solid #1B64DA; color: #1B64DA; border-radius: 999px; padding: 14px 32px; font-size: 34px; font-weight: 700">국회 예산 통과</div>
<div style="background: #16202E; color: #FFFFFF; border-radius: 24px; padding: 14px 36px; font-size: 40px; font-weight: 900">2027 확정</div></div>
<div style="margin-top: 80px; display: flex; flex-direction: column; gap: 28px">
<h1 style="margin: 0; font-size: 100px; line-height: 1.22; font-weight: 900; letter-spacing: -2px">내년부터<br>청년이 받는 것<br>3가지 확정</h1>
<p style="margin: 0; font-size: 40px; line-height: 1.5; color: #4E5968">문화패스 · 미래적금 · 첫 취업 지원</p></div>
<div style="margin-top: auto; display: flex; justify-content: space-between; align-items: flex-end">
<div style="display: flex; flex-direction: column; gap: 20px"><div style="font-size: 36px; font-weight: 700; color: #1B64DA">밀어서 확인 →</div><div style="font-size: 34px; font-weight: 900">챙김24</div></div>
<div style="width: 340px; height: 340px; border-radius: 50%; background: url(LOGO) center/cover"></div></div>
</div>'''
k2 = item(1, '문화생활', '청년문화패스<br>19~34세 누구나', ['대상: 19~20세 → 19~34세 청년 누구나', '공연·전시·영화·도서에 체육까지', '국비 기준 수도권 10만 원 · 비수도권 15만 원'], '신청 일정은 아직 발표 전이에요')
k3 = item(2, '목돈 마련', '청년미래적금<br>소득 상관없이 가입', ['일반형 개인·가구 소득 요건 폐지', '우대형 정부 기여금 12% → 15%', '지방 중소기업 재직 청년은 25% 트랙 신설'], '월 최대 50만 원, 만 19~34세 대상이에요')
k4 = item(3, '취업 준비', '취업 경험 없어도<br>구직촉진수당', ['청년 첫 취업지원제도 신설, 16만 명 지원', '구직촉진수당 월 60만 → 65만 원', '진로 탐색·일경험·훈련·취업 알선 연계'], '세부 신청 요건은 발표 전이에요')
k5 = f'''{CW}
{top('정리·출처', 5, 5)}
<h2 style="margin: 48px 0 0; font-size: 72px; line-height: 1.25; font-weight: 900; letter-spacing: -1px">저장해 두면<br>신청 열릴 때 알려 드려요</h2>
<div style="margin-top: 40px; background: #FFFFFF; border-radius: 28px; padding: 36px 40px; display: flex; flex-direction: column; gap: 16px; font-size: 36px; font-weight: 700">
<div>① 청년문화패스 19~34세, 최대 15만 원</div><div>② 청년미래적금 소득 요건 폐지</div><div>③ 구직촉진수당 월 65만 원</div></div>
<div style="margin-top: 28px; background: #FFFFFF; border-radius: 28px; padding: 32px 40px; display: flex; flex-direction: column; gap: 14px; font-size: 30px; line-height: 1.45">
<div><b style="color: #1B64DA">출처</b> 문화체육관광부·금융위원회·고용노동부 2027년 예산 확정 발표(2026.12.3.)</div>
<div><b style="color: #1B64DA">확인 기준일</b> 2026.12.5 · 12월 2일 국회 본회의 통과 예산 기준</div></div>
<div style="margin-top: auto; display: flex; flex-direction: column; gap: 10px"><div style="font-size: 36px; font-weight: 700; color: #1B64DA">친구에게 공유해 주세요</div><div style="font-size: 34px; font-weight: 900">챙김24</div><div style="font-size: 28px; color: #4E5968">개인이 운영하는 비공식 정보 계정입니다</div></div>
</div>'''
def cmpbody(tagline, h1, rows, note, src):
    return f'''{RW}
{chip(tagline)}
<h1 style="margin: 24px 0 0; font-size: 68px; line-height: 1.2; font-weight: 900; letter-spacing: -1px">{h1}</h1>
<div style="margin-top: 40px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 32px"><div style="text-align: center; font-size: 50px; font-weight: 900">2026년</div><div style="text-align: center; font-size: 50px; font-weight: 900; color: #1B64DA">2027년</div></div>
<div style="margin-top: 24px; display: flex; flex-direction: column; gap: 26px">{''.join(crow(*r) for r in rows)}</div>
<div style="margin-top: 32px; background: #DCE8FF; border-radius: 24px; padding: 24px 32px; font-size: 30px; line-height: 1.45; font-weight: 700">{note}</div>
<div style="margin-top: 20px; font-size: 24px; color: #4E5968">{src}</div>
</div>'''
s_cover = rcover('국회 예산 통과', '청년미래적금<br>내년엔 연봉<br>상관없이 가입', '우대형 기여금 15%로')
s_body = cmpbody('2027년 확정', '청년미래적금,<br>올해와 내년 비교', [('가입 소득 요건','총급여 7,500만 원 이하<br>가구 중위 200% 이하','일반형 소득 요건<br>폐지'),('우대형 정부 기여금','납입액의 12%','납입액의 15%'),('지방 중소기업 재직','—','납입액의 25%<br>트랙 신설')], '만 19~34세, 월 최대 50만 원 납입은 그대로예요.<br>다음 모집 일정은 발표되면 알려 드릴게요.', '출처 금융위원회 2027년 예산 확정 발표(2026.12.3.)')
j_cover = rcover('국회 예산 통과', '취업 경험 없어도<br>구직촉진수당<br>월 65만 원', '청년 첫 취업지원제도 신설')
j_body = cmpbody('2027년 확정', '구직촉진수당,<br>올해와 내년 비교', [('월 수당','60만 원','65만 원'),('제도','국민취업지원제도','청년 첫 취업지원제도<br>신설 · 16만 명'),('함께 받는 서비스','취업 지원 서비스','진로 탐색·일경험·<br>훈련·취업 알선')], '세부 신청 요건과 일정은 아직 발표 전이에요.<br>발표되면 바로 정리해 드릴게요.', '출처 고용노동부 2027년 예산 확정 발표(2026.12.3.)')
boards = [('Y1Cover','청년 확정 3가지 1 표지',k1,'c'),('Y2Pass','청년 확정 3가지 2 문화패스',k2,'c'),('Y3Save','청년 확정 3가지 3 미래적금',k3,'c'),('Y4Job','청년 확정 3가지 4 첫 취업',k4,'c'),('Y5Close','청년 확정 3가지 5 정리',k5,'c'),
 ('ReelSaveCover','릴스 · 미래적금 확정 표지',s_cover,'r'),('ReelSaveBody','릴스 · 미래적금 확정 본문',s_body,'r'),('ReelJobCover','릴스 · 구직촉진수당 표지',j_cover,'r'),('ReelJobBody','릴스 · 구직촉진수당 본문',j_body,'r')]
cv = json.loads((P/'canvas.json').read_text(encoding='utf-8'))
ci=ri=0
for name,title,body,kind in boards:
    fn=name+'.dc.html'
    head=re.sub(r'<title>.*?</title>', f'<title>{title}</title>', RHEAD)
    (P/fn).write_text(head+body+'\n'+(CTAIL if kind=='c' else RTAIL), encoding='utf-8')
    if kind=='c': cv['boards'][fn]={"x":ci*1160,"y":14680,"w":1080,"h":1350,"title":'12/6 캐러셀 · '+title}; ci+=1
    else: cv['boards'][fn]={"x":ri*1160,"y":16160,"w":1080,"h":1920,"title":'12/6 '+title}; ri+=1
    if fn not in cv['order']: cv['order'].append(fn)
(P/'canvas.json').write_text(json.dumps(cv, ensure_ascii=False, separators=(',',':')), encoding='utf-8')
print('ok')
