"""릴스 보드 생성 공용 함수 (build_1221~1229의 scene()을 12/29 보드 출력에서 복원).
사용: from scene_lib import scene, hl, write_boards
  scene(theme, tag, hook, items, src, endcard, kind='num'|'check')
    theme: 'blue' | 'white' | 'navy'
    hook: HTML (hl()로 강조, <br>로 줄바꿈, 3줄 이내)
    items: [(제목, 보조줄), ...] 4개
    endcard: HTML ('📌 저장해 두고<br>…' / '✈️ ○○에게<br>지금 보내 주세요')
  write_boards([(Name, title, body), ...], Y) → project/*.dc.html + canvas.json 갱신
"""
import json, re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from _lib1206 import P, RHEAD, RTAIL, F

TH = {
    'white': dict(bg='#FFFFFF', fg='#16202E', chip='#1B64DA', tag='#4E5968', hl='#1B64DA', card='#EAF2FF', src='#4E5968', end='#1B64DA'),
    'navy':  dict(bg='#16202E', fg='#FFFFFF', chip='#1B64DA', tag='#B8C4D6', hl='#FFD43B', card='#FFFFFF', src='#B8C4D6', end='#1B64DA'),
    'blue':  dict(bg='#1B64DA', fg='#FFFFFF', chip='#16202E', tag='#DCE8FF', hl='#FFD43B', card='#FFFFFF', src='#DCE8FF', end='#16202E'),
}

def hl(text, color='#FFD43B'):
    return f'<span style="color: {color}">{text}</span>'

def scene(theme, tag, hook, items, src, endcard, kind='num'):
    t = TH[theme]
    cards = ''
    for i, (a, b) in enumerate(items, 1):
        if kind == 'check':
            icon = '<div style="flex: none; width: 60px; height: 60px; border-radius: 16px; border: 6px solid #1B64DA; box-sizing: border-box"></div>'
        else:
            icon = f'<div style="flex: none; width: 60px; height: 60px; border-radius: 50%; background: #1B64DA; color: #FFFFFF; font-size: 34px; font-weight: 900; display: flex; align-items: center; justify-content: center">{i}</div>'
        cards += (f'<div data-step="{i}" style="background: {t["card"]}; color: #16202E; border-radius: 28px; padding: 28px 32px; display: flex; gap: 26px; align-items: center">{icon}\n'
                  f'<div style="display: flex; flex-direction: column; gap: 6px"><div style="font-size: 40px; font-weight: 900; line-height: 1.25">{a}</div>'
                  f'<div style="font-size: 29px; line-height: 1.4; color: #1B64DA; font-weight: 700">{b}</div></div></div>')
    n = len(items)
    return f'''<div style="width: 1080px; height: 1920px; box-sizing: border-box; padding: 250px 80px 400px; background: {t["bg"]}; color: {t["fg"]}; {F}; display: flex; flex-direction: column; position: relative">
<div data-step="0" style="display: flex; align-items: center; gap: 20px"><div style="background: {t["chip"]}; color: #FFFFFF; border-radius: 999px; padding: 10px 28px; font-size: 32px; font-weight: 900">챙김24</div><div style="font-size: 32px; font-weight: 700; color: {t["tag"]}">{tag}</div></div>
<h1 data-step="0" style="margin: 28px 0 0; font-size: 80px; line-height: 1.22; font-weight: 900; letter-spacing: -2px">{hook}</h1>
<div style="margin-top: 40px; display: flex; flex-direction: column; gap: 20px">{cards}</div>
<div data-step="{n}" style="margin-top: 24px; font-size: 24px; color: {t["src"]}">{src}</div>
<div data-end="1" style="display: none; position: absolute; inset: 0; background: rgba(10,16,28,0.62)"><div style="position: absolute; left: 80px; right: 80px; top: 760px; background: {t["end"]}; color: #FFFFFF; border-radius: 36px; padding: 56px 40px; text-align: center; font-size: 58px; font-weight: 900; line-height: 1.35; box-shadow: 0 16px 48px rgba(0,0,0,0.35)">{endcard}</div></div>
</div>'''

def write_boards(boards, Y):
    cv = json.loads((P/'canvas.json').read_text(encoding='utf-8'))
    for i, (name, title, body) in enumerate(boards):
        fn = name + '.dc.html'
        head2 = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', RHEAD)
        (P/fn).write_text(head2 + body + '\n' + RTAIL, encoding='utf-8')
        cv['boards'][fn] = {"x": i*1160, "y": Y, "w": 1080, "h": 1920, "title": title}
        if fn not in cv['order']: cv['order'].append(fn)
    (P/'canvas.json').write_text(json.dumps(cv, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
