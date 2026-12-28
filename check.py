# notes.json 점검: 영어 글(en)이 항목마다 있고 한국어와 줄 수가 같은지 본다. 커밋 전에 `python -X utf8 check.py`
import io, json, re, sys

d = json.load(io.open('notes.json', encoding='utf-8'))
bad = []
for i, e in enumerate(d['entries']):
    tag, en, dt = f"{e['date']} {e['title'][:24]}", e.get('en'), e.get('detail') or {}
    if not en:
        bad.append(f'{tag}: en 없음')  # 없으면 영어 화면에서 한국어로 보이고 "Korean only"가 붙는다
        continue
    for k in ('title', 'why', 'where'):
        src = e['title'] if k == 'title' else dt.get(k, '')
        if bool(src) != bool(en.get(k)):
            bad.append(f'{tag}: en.{k}가 비었거나 남음')
    for k in ('items', 'how'):
        src = e.get('items', []) if k == 'items' else dt.get('how', [])
        if len(src) != len(en.get(k, [])):
            bad.append(f"{tag}: en.{k} {len(en.get(k, []))}줄, 한국어 {len(src)}줄")
    for a, b in zip(dt.get('how', []), en.get('how', [])):
        if re.match(r'^전:.*→\s*후:', a) and not re.match(r'^Before: .*→ After: ', b):
            bad.append(f'{tag}: 전→후 줄이 "Before: … → After: …" 꼴이 아님: {b[:50]}')
bad += [f"{e['date']} {e['title'][:24]}: 모르는 repo {e['repo']}" for e in d['entries'] if e.get('repo') not in (None, 'aidpage-atlas')]  # 틀리면 커밋 링크가 죽는다
tags = {t for e in d['entries'] for t in e.get('tags', [])}
bad += [f'tags_en에 없는 태그: {t}' for t in sorted(tags - set(d.get('tags_en', {})))]
bad += [f"마일스톤 {m['date']}: text_en 없음" for m in d['milestones'] if not m.get('text_en')]
bad += [f"프로젝트 {p['id']}: desc_en 없음" for p in d['projects'] if not p.get('desc_en')]
print('\n'.join(bad) if bad else f"OK · 항목 {len(d['entries'])}건 모두 영어 있음")
sys.exit(1 if bad else 0)
