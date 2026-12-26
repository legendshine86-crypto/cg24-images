import json,sys,statistics as st
d={x['media_id']:x for x in json.load(open(sys.argv[1]))['data'] if x.get('media_id')}
fol=[x['followers_count'] for x in json.load(open(sys.argv[1]))['data'] if not x.get('media_id')]
S="""12/11 12 A Y 18431675578158398 국가장학금
12/11 19 C - 18367609723221120 국민연금절반
12/11 21 B - 18106121975544635 12/31마감체크
12/12 12 B - 17991798078091181 월세세액공제
12/12 19 A K 18204072355380617 출산4가지
12/12 21 C - 18077321120783541 18살연금
12/13 12 C - 17993219618904207 실손24
12/13 19 B - 17908955538605212 모두의카드
12/13 21 A T 18132371744482438 문화누리
12/14 12 A Y 18130757149687416 건강검진
12/14 19 C - 17992617249089118 최저시급
12/16 20 A T 18019225443003696 연금저축
12/16 21 A Y 17972283441210385 고3장학금
12/17 12 C - 18070997411577127 청년월세
12/17 19 A T 18146314783721535 고향사랑
12/17 21 A Y 18124230769966178 결혼세액공제
12/18 12 A T 18135749876485976 문화예술패스
12/18 19 B - 17960560152323695 전세체크
12/18 21 A T 18119581622109751 K-패스
12/19 12 C - 17947493238389312 운전면허
12/19 19 A Y 18089310524343655 중소기업감면
12/19 21 A P 18101599574407185 기초연금
12/20 12 A K 18000910011113352 임신바우처
12/20 19 C - 18014701694779227 여권
12/20 21 A Y 17883570804564220 구직촉진
12/21 12 B - 17925611301534377 퇴사체크
12/21 19 A K 18123856205321438 예비소집
12/21 21 A K 17996889696064099 첫만남
12/22 12 A Y 18665505265055288 이사신고
12/22 19 A Y 17921965365262678 장병적금
12/22 21 C - 18034840592863798 카드포인트
12/23 12 C - 17868598281696053 모바일주민증
12/23 19 A Y 18126510173059305 첫집취득세
12/23 21 A P 17970836499247372 국민연금63
12/24 12 A Y 18114592714897791 동물등록
12/24 19 B - 18663719431055354 첫출근체크
12/24 21 A P 17918763015574574 65세접종
12/25 12 A K 18119166988864139 육아휴직
12/25 19 C - 18122908832004389 자동차검사
12/25 21 A P 18116671487231549 장기요양"""
rows=[]
for l in S.splitlines():
    dt,sl,t,sub,mid,tp=l.split()
    x=d.get(mid)
    if not x: print('missing',mid,tp); continue
    rows.append(dict(dt=dt,sl=sl,t=t,sub=sub,tp=tp,r=x['media_reach'] or 0,ss=(x['media_saved'] or 0)+(x['media_shares'] or 0)))
def summ(n,sel):
    if sel: print(f"| {n} | {len(sel)} | {st.mean(x['r'] for x in sel):.1f} | {st.median(x['r'] for x in sel):.0f} | {sum(x['ss'] for x in sel):.0f} |")
print('| 구분 | 개수 | 평균 도달 | 중앙값 | 저장+공유 |\n|---|---|---|---|---|')
for t in 'ABC': summ(t,[x for x in rows if x['t']==t])
for k,n in [('P','A 부모님 세대'),('K','A 출산·육아'),('Y','A 청년·생활 이벤트'),('T','A 팁형')]: summ(n,[x for x in rows if x['sub']==k])
for s in ['12','19','21']: summ(s+'시대',[x for x in rows if x['sl']==s])
late=[x for x in rows if x['dt']>='12/22']
summ('12/22 이후',late)
for t in 'ABC': summ(' 12/22 이후 '+t,[x for x in late if x['t']==t])
summ('전체',rows)
print('followers now',fol)
print('Y detail',[(x['tp'],x['r']) for x in rows if x['sub']=='Y'])
print('late detail',[(x['tp'],x['r']) for x in late])
