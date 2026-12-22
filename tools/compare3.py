import json,statistics as st,sys
d=json.load(open(sys.argv[1]))['data']
m=[x for x in d if x['media_id']]
# chronological order in API: per day reversed; build explicit list (oldest first) of new-format reels
# (date, slot, type, subtype, topic, reach, save, share)
R={x['media_id']:x for x in m}
ids=[x['media_id'] for x in m]
def g(i): x=m[i]; return x['media_reach'],x['media_saved'],x['media_shares']
rows=[]
spec=[ # index, date, slot, type, sub, topic
(8,'12/11','12','A','LE','국가장학금 대학생'),(7,'12/11','19','C','','국민연금 절반'),(6,'12/11','21','B','','12/31 마감 체크'),
(11,'12/12','12','B','','월세 세액공제'),(10,'12/12','19','A','LE','출산 4가지'),(9,'12/12','21','C','','18살 연금'),
(14,'12/13','12','C','','실손24'),(13,'12/13','19','B','','모두의 카드'),(12,'12/13','21','A','TIP','문화누리'),
(17,'12/14','12','A','LE','건강검진'),(16,'12/14','19','C','','최저시급'),
(19,'12/16','20','A','TIP','연금저축'),(18,'12/16','21','A','LE','고3 장학금'),
(22,'12/17','12','C','','청년월세'),(21,'12/17','19','A','TIP','고향사랑'),(20,'12/17','21','A','LE','결혼세액공제'),
(25,'12/18','12','A','TIP','문화예술패스'),(24,'12/18','19','B','','전세 체크'),(23,'12/18','21','A','TIP','K-패스'),
(28,'12/19','12','C','','운전면허'),(27,'12/19','19','A','LE','중소기업 감면'),(26,'12/19','21','A','LE','기초연금'),
(31,'12/20','12','A','LE','임신 바우처'),(30,'12/20','19','C','','여권'),(29,'12/20','21','A','LE','구직촉진수당'),
(34,'12/21','12','B','','퇴사 체크'),(33,'12/21','19','A','LE','예비소집'),(32,'12/21','21','A','LE','첫만남'),
]
for i,dt,sl,t,sub,tp in spec:
    r,s,sh=g(i); rows.append(dict(date=dt,slot=sl,t=t,sub=sub,tp=tp,reach=r,ss=s+sh,save=s,share=sh))
def summ(name,sel):
    if not sel: return
    print(f"| {name} | {len(sel)} | {st.mean(x['reach'] for x in sel):.1f} | {st.median(x['reach'] for x in sel):.0f} | {sum(x['ss'] for x in sel):.0f} |")
print('| 구분 | 개수 | 평균 도달 | 중앙값 | 저장+공유 |\n|---|---|---|---|---|')
for t,n in [('A','A 전달형'),('B','B 자가진단형'),('C','C 몰랐던 사실형')]: summ(n,[x for x in rows if x['t']==t])
summ('A 인생 이벤트형',[x for x in rows if x['sub']=='LE'])
summ('A 돈 아끼기 팁형',[x for x in rows if x['sub']=='TIP'])
for sl,n in [('12','12:15'),('19','19:00'),('21','21:20')]: summ(n,[x for x in rows if x['slot']==sl])
summ('전체(12/11~12/21)',rows)
summ('최근 3일(12/19~21)',[x for x in rows if x['date'] in('12/19','12/20','12/21')])
print('\nTIP:',[(x['tp'],x['reach']) for x in rows if x['sub']=='TIP'])
print('B:',[(x['tp'],x['reach'],x['ss']) for x in rows if x['t']=='B'])
print('C:',[(x['tp'],x['reach'],x['ss']) for x in rows if x['t']=='C'])
