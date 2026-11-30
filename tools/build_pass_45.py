import json, re, pathlib
P = pathlib.Path('/home/claude/chaenggim/project')
src = (P/'Energy1Cover.dc.html').read_text(encoding='utf-8')
m = re.search(r'<div style="width: 1080px.*?</x-dc>', src, re.S)
HEAD, TAIL = src[:m.start()], src[m.end()-len('</x-dc>'):].replace('"height":1440','"height":1350')
WRAP = '<div style="width: 1080px; height: 1350px; box-sizing: border-box; padding: 72px 80px; background: #EAF2FF; color: #16202E; font-family: \'Noto Sans KR\', sans-serif; display: flex; flex-direction: column; word-break: keep-all">'
def top(label, n):
    return f'''<div style="display: flex; justify-content: space-between; align-items: center">
<div style="background: #1B64DA; color: #FFFFFF; border-radius: 999px; padding: 12px 32px; font-size: 34px; font-weight: 700">{label}</div>
<div style="font-size: 32px; font-weight: 700; color: #4E5968">{n} / 6</div>
</div>'''
def h2(t): return f'<h2 style="margin: 48px 0 0; font-size: 76px; line-height: 1.2; font-weight: 900; letter-spacing: -1px">{t}</h2>'
FOOT = '''<div style="margin-top: auto; display: flex; justify-content: space-between; align-items: center">
<div style="font-size: 30px; color: #4E5968">출처와 기준일은 마지막 장에</div>
<div style="font-size: 34px; font-weight: 900">챙김24</div>
</div>'''
NUM = '<div style="width: 64px; height: 64px; border-radius: 50%; background: #1B64DA; color: #FFFFFF; font-size: 36px; font-weight: 900; display: flex; align-items: center; justify-content: center; flex-shrink: 0">{n}</div>'
ICON = '<svg aria-hidden="true" width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#1B64DA" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0"><circle cx="12" cy="12" r="9"></circle><path d="M12 7v6"></path><path d="M12 16.5v.5"></path></svg>'
def numcard(n, t, s):
    return f'''<div style="background: #FFFFFF; border-radius: 28px; padding: 30px 40px; display: flex; align-items: flex-start; gap: 28px">
{NUM.format(n=n)}
<div style="display: flex; flex-direction: column; gap: 8px"><div style="font-size: 40px; font-weight: 700">{t}</div><div style="font-size: 30px; line-height: 1.4; color: #4E5968">{s}</div></div>
</div>'''
def stepcard(n, t):
    return f'''<div style="background: #FFFFFF; border-radius: 28px; padding: 30px 40px; display: flex; align-items: center; gap: 28px">
{NUM.format(n=n)}
<div style="font-size: 44px; font-weight: 700">{t}</div>
</div>'''
def catcard(cat, names, note=None):
    n = f'<div style="font-size: 30px; line-height: 1.4; color: #4E5968">{note}</div>' if note else ''
    return f'''<div style="background: #FFFFFF; border-radius: 28px; padding: 24px 40px; display: flex; flex-direction: column; gap: 6px">
<div style="font-size: 32px; font-weight: 900; color: #1B64DA">{cat}</div>
<div style="font-size: 38px; font-weight: 700">{names}</div>{n}
</div>'''
def tipcard(t, s):
    return f'''<div style="background: #FFFFFF; border-radius: 28px; padding: 34px 40px; display: flex; align-items: flex-start; gap: 28px">
{ICON}
<div style="display: flex; flex-direction: column; gap: 10px"><div style="font-size: 44px; font-weight: 700">{t}</div><div style="font-size: 32px; line-height: 1.4; color: #4E5968">{s}</div></div>
</div>'''
def callout(t, mt=40): return f'<div style="margin-top: {mt}px; background: #DCE8FF; border-radius: 28px; padding: 32px 40px; font-size: 38px; line-height: 1.45; font-weight: 700">{t}</div>'
def rows(items, w=170):
    return ''.join(f'<div style="display: flex; gap: 24px"><div style="width: {w}px; flex-shrink: 0; font-weight: 900; color: #1B64DA">{k}</div><div>{v}</div></div>\n' for k, v in items)
def stack(inner, mt=40): return f'<div style="margin-top: {mt}px; display: flex; flex-direction: column; gap: 24px">\n{inner}\n</div>'

boards = {}
boards['Pass1Cover'] = ('청년문화예술패스 표지', '게시물 2 · 청년문화예술패스 1 표지', f'''{WRAP}
<div style="display: flex; justify-content: space-between; align-items: center">
<div style="border: 4px solid #1B64DA; color: #1B64DA; border-radius: 999px; padding: 14px 32px; font-size: 34px; font-weight: 700">사용 마감 임박</div>
<div style="background: #16202E; color: #FFFFFF; border-radius: 24px; padding: 14px 36px; font-size: 46px; font-weight: 900">D-30</div>
</div>
<div style="margin-top: 60px; display: flex; flex-direction: column; align-items: flex-start; gap: 28px">
<div style="background: #1B64DA; color: #FFFFFF; border-radius: 999px; padding: 12px 32px; font-size: 36px; font-weight: 700">청년문화예술패스</div>
<h1 style="margin: 0; font-size: 104px; line-height: 1.2; font-weight: 900; letter-spacing: -2px">안 쓴 문화 포인트<br>12월 31일 소멸</h1>
<p style="margin: 4px 0 0; font-size: 40px; line-height: 1.5; color: #4E5968">2006·2007년생이 받은 공연·전시·영화·도서 포인트, 올해 안에 써야 해요</p>
</div>
<div style="margin-top: auto; display: flex; justify-content: space-between; align-items: flex-end">
<div style="display: flex; flex-direction: column; gap: 20px">
<div style="font-size: 36px; font-weight: 700; color: #1B64DA">밀어서 사용처 확인 →</div>
<div style="font-size: 34px; font-weight: 900">챙김24</div>
</div>
<div style="width: 400px; height: 400px; box-sizing: border-box; border: 6px dashed #1B64DA; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 34px; font-weight: 700; color: #1B64DA; background: #F7FAFF">캐릭터 자리</div>
</div>
</div>''')
boards['Pass2Check'] = ('청년문화예술패스 해당 여부', '게시물 2 · 청년문화예술패스 2 해당 여부', f'''{WRAP}
{top('해당 여부', 2)}
{h2('나도 해당될까?<br>2가지만 확인하세요')}
{stack(numcard(1, '올해 패스를 발급받았다', '2006·2007년생 대상, 수도권 15만 원·비수도권 20만 원') + chr(10) + numcard(2, '포인트가 아직 남아 있다', '청년문화예술패스 누리집 마이페이지나 판매처 결제 화면에서 잔액 확인'))}
{callout('올해 신청은 11월 30일에 끝났어요. 못 받았다면 마지막 장의 내년 계획을 보세요')}
{FOOT}
</div>''')
boards['Pass3Where'] = ('청년문화예술패스 사용처', '게시물 2 · 청년문화예술패스 3 사용처', f'''{WRAP}
{top('사용처', 3)}
{h2('어디에 쓸 수 있나?<br>협력판매처 9곳')}
{stack(catcard('공연·전시', 'NOL 티켓 · 예스24 티켓 · 티켓링크 · 멜론티켓') + chr(10) + catcard('영화', 'CGV · 롯데시네마 · 메가박스', '수도권 2회, 비수도권 4회까지') + chr(10) + catcard('도서', '서점ON · 예스24 도서', '도서에 쓸 수 있는 한도가 따로 있어요'))}
{callout('횟수와 한도는 결제 화면에서 다시 확인하세요')}
{FOOT}
</div>''')
boards['Pass4How'] = ('청년문화예술패스 사용 방법', '게시물 2 · 청년문화예술패스 4 사용 방법', f'''{WRAP}
{top('사용 방법', 4)}
{h2('어떻게 쓰나?<br>결제할 때 포인트 선택')}
{stack(stepcard(1, '협력판매처에 본인 계정으로 로그인') + chr(10) + stepcard(2, '예매·구매할 작품이나 책 고르기') + chr(10) + stepcard(3, '결제 단계에서 패스 포인트 선택'))}
<div style="margin-top: 28px; background: #DCE8FF; border-radius: 28px; padding: 32px 40px; display: flex; flex-direction: column; gap: 16px; font-size: 34px; line-height: 1.4">
{rows([('결제 방식', '온라인 구매에만 사용'), ('모자라면', '차액은 내 돈으로 함께 결제'), ('예시', '5만 원 티켓 = 포인트 2만 + 본인 3만')])}</div>
{FOOT}
</div>''')
boards['Pass5Tip'] = ('청년문화예술패스 놓치기 쉬운 것', '게시물 2 · 청년문화예술패스 5 놓치기 쉬운 것', f'''{WRAP}
{top('놓치기 쉬운 것', 5)}
{h2('이러면 포인트가<br>그냥 사라져요')}
{stack(tipcard('12월 31일을 넘김', '남은 포인트는 내년으로 넘어가지 않아요') + chr(10) + tipcard('취소를 내년에 함', '12월 31일까지 취소해야 포인트가 돌아와요. 수수료는 판매처 규정대로'))}
<div style="margin-top: 40px; background: #1B64DA; color: #FFFFFF; border-radius: 28px; padding: 34px 40px; display: flex; justify-content: space-between; align-items: center; gap: 32px">
<div style="display: flex; flex-direction: column; gap: 14px"><div style="font-size: 30px; font-weight: 900">챙김 한마디</div><div style="font-size: 40px; line-height: 1.45; font-weight: 700">연말 공연은 빨리 매진돼요. 이번 주에 예매해 두세요</div></div>
<div style="width: 150px; height: 150px; box-sizing: border-box; border: 5px dashed #FFFFFF; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 24px; font-weight: 700; flex-shrink: 0">캐릭터</div>
</div>
{FOOT}
</div>''')
boards['Pass6Close'] = ('청년문화예술패스 마무리', '게시물 2 · 청년문화예술패스 6 내년 계획·출처', f'''{WRAP}
{top('내년 계획', 6)}
<h2 style="margin: 48px 0 0; font-size: 72px; line-height: 1.25; font-weight: 900; letter-spacing: -1px">내년엔 만 34세까지<br>넓어질 예정이에요</h2>
<div style="margin-top: 40px; background: #FFFFFF; border-radius: 28px; padding: 36px 40px; display: flex; flex-direction: column; gap: 18px; font-size: 34px; line-height: 1.4">
<div style="font-size: 30px; font-weight: 900; color: #1B64DA">2027년 청년문화패스 · 정부 예산안 기준</div>
{rows([('대상', '만 19~20세 → 만 19~34세'), ('분야', '공연·전시·영화·도서 + 체육'), ('금액', '수도권 10만 원 · 비수도권 15만 원')], 120)}<div style="font-size: 28px; color: #4E5968">국회에서 예산이 확정된 뒤 달라질 수 있어요</div>
</div>
<div style="margin-top: 28px; background: #FFFFFF; border-radius: 28px; padding: 36px 40px; display: flex; flex-direction: column; gap: 18px; font-size: 34px; line-height: 1.4">
{rows([('출처', '대한민국 정책브리핑 카드뉴스(2026.11.13.), 문화체육관광부 2027년 예산안'), ('확인 기준일', '2026.11.29')], 190)}</div>
<div style="margin-top: auto; display: flex; justify-content: space-between; align-items: flex-end">
<div style="display: flex; flex-direction: column; gap: 14px">
<div style="font-size: 36px; font-weight: 700; color: #1B64DA">저장해 두고 12월 31일 전에 다시 보세요</div>
<div style="font-size: 34px; font-weight: 900">챙김24</div>
<div style="font-size: 28px; color: #4E5968">개인이 운영하는 비공식 정보 계정입니다</div>
</div>
<div style="width: 160px; height: 160px; box-sizing: border-box; border: 5px dashed #1B64DA; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 24px; font-weight: 700; color: #1B64DA; background: #F7FAFF; flex-shrink: 0">캐릭터</div>
</div>
</div>''')

cv = json.loads((P/'canvas.json').read_text(encoding='utf-8'))
for i, (name, (title, btitle, body)) in enumerate(boards.items()):
    fn = name + '.dc.html'
    (P/fn).write_text(HEAD.replace('<title>에너지바우처 표지</title>', f'<title>{title}</title>') + body + '\n' + TAIL, encoding='utf-8')
    cv['boards'][fn] = {"x": i*1160, "y": 5160, "w": 1080, "h": 1350, "title": btitle}
    if fn not in cv['order']: cv['order'].append(fn)
(P/'canvas.json').write_text(json.dumps(cv, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print('built', list(boards))
