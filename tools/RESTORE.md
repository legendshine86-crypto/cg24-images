# 작업 환경 복원 (클라우드 환경이 바뀌어 /home/claude/chaenggim 이 사라졌을 때)
1. mkdir -p /home/claude/chaenggim/{project,tools,audio,out}
2. 저장소 tools/*.py → /home/claude/chaenggim/tools/, audio/cg24_bgm_01.m4a → /home/claude/chaenggim/audio/, experiments.md → /home/claude/chaenggim/
3. 캔버스 아티팩트(757d4135-…) read_file paths로 project/canvas.json, ReelWage10.dc.html, ProfileA.dc.html(+참고용 최근 보드)를 받아 project/에 둔다
4. ProfileA.dc.html을 1080x1080으로 렌더해 out/chaenggim24_profile_A_blue.png (render_profile.py 참고)
5. 새 보드는 scene_lib.py의 scene()/write_boards()로 만든다 (build_1221~1229 대체, 12/29 보드와 바이트 동일 확인)
