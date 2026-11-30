import json, re, pathlib
P = pathlib.Path('/home/claude/chaenggim/project')
src = (P/'Energy1Cover.dc.html').read_text(encoding='utf-8')
m = re.search(r'<div style="width: 1080px.*?</x-dc>', src, re.S)
HEAD, TAIL = src[:m.start()], src[m.end()-len('</x-dc>'):].replace('"height":1440', '"height":1080')
assert '"height":1080' in TAIL
def wrap(bg, color, inner):
    return f'''<div style="width: 1080px; height: 1080px; box-sizing: border-box; background: {bg}; color: {color}; font-family: 'Noto Sans KR', sans-serif; display: flex; flex-direction: column; align-items: center; justify-content: center; word-break: keep-all">
{inner}
</div>'''
CHECK = '<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"></path></svg>'
boards = {
 'ProfileA': ('프로필 사진 A', '프로필 사진 A · 블루 바탕', wrap('#1B64DA', '#FFFFFF', '''<div style="font-size: 330px; line-height: 1; font-weight: 900; letter-spacing: -8px">챙김</div>
<div style="margin-top: 44px; background: #FFFFFF; color: #1B64DA; border-radius: 999px; padding: 6px 84px 18px; font-size: 210px; line-height: 1; font-weight: 900; letter-spacing: -4px">24</div>''')),
 'ProfileB': ('프로필 사진 B', '프로필 사진 B · 밝은 바탕 + 체크', wrap('#EAF2FF', '#16202E', f'''<div style="width: 330px; height: 330px; border-radius: 50%; background: #1B64DA; display: flex; align-items: center; justify-content: center">{CHECK.format(s=230, c='#FFFFFF')}</div>
<div style="margin-top: 48px; font-size: 230px; line-height: 1; font-weight: 900; letter-spacing: -6px">챙김<span style="color: #1B64DA">24</span></div>''')),
 'ProfileC': ('프로필 사진 C', '프로필 사진 C · 남색 바탕', wrap('#16202E', '#FFFFFF', '''<div style="font-size: 330px; line-height: 1; font-weight: 900; letter-spacing: -8px">챙김</div>
<div style="margin-top: 24px; font-size: 330px; line-height: 1; font-weight: 900; letter-spacing: -6px; color: #5B9BFF">24</div>''')),
}
cv = json.loads((P/'canvas.json').read_text(encoding='utf-8'))
for i, (name, (title, btitle, body)) in enumerate(boards.items()):
    fn = name + '.dc.html'
    (P/fn).write_text(HEAD.replace('<title>에너지바우처 표지</title>', f'<title>{title}</title>') + body + '\n' + TAIL, encoding='utf-8')
    cv['boards'][fn] = {"x": i*1160, "y": 6720, "w": 1080, "h": 1080, "title": btitle}
    if fn not in cv['order']: cv['order'].append(fn)
(P/'canvas.json').write_text(json.dumps(cv, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print('built', list(boards))
