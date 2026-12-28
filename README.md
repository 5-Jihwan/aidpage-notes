# AidPage 패치 노트

세 프로젝트 — [AidPage](https://5-jihwan.github.io/aidpage/)(재난 지원제도 안내), [AidPage Atlas](https://5-jihwan.github.io/aidpage/atlas.html)(시군구 재난 프로파일 도감), AidPage Simulator(대피 접근 계산, 연구 트랙) — 의 변경 기록을 한 사이트에서 프로젝트별로 나눠 보여 준다. https://5-jihwan.github.io/aidpage-notes/

- `index.html` — 정적 페이지 한 장. `notes.json`을 읽어 날짜별 기록·마일스톤·태그 필터·검색·펼침 상세(왜/무엇이 어떻게/어디서/원 커밋)를 그린다. 머리말의 `English`/`한국어` 단추로 언어를 바꾼다(주소 `?lang=en`으로도 열린다. 고른 적이 없으면 앱에서 쓰는 언어, 그다음 브라우저 언어를 따르고 한국어가 아니면 영어).
- `notes.json` — 기록 본문. 앱 저장소 커밋에서 사람이 바꾼 것만 뽑아 사용자 말로 다시 적는다. 자동 수집 커밋(`live …`, `ref: …`)은 제외. 정부 지원 기준의 변경 이력은 앱 안 `rules/changelog.json`이 따로 담당한다.

항목 추가: `entries[]` 맨 앞에 `{date, project, version, title, items[], tags[], commits[], detail:{why, how[], where, commits:[{hash,msg}]}}`를 넣는다. `how`의 각 줄은 가능하면 `전: … → 후: …` 꼴. 원 커밋이 본 저장소(aidpage)가 아닌 곳에 있으면 `repo: "aidpage-atlas"`를 넣는다(커밋 링크가 그 저장소로 간다).

영어: 같은 항목에 `en:{title, items[], why, how[], where}`를 함께 넣는다. `items`와 `how`는 한국어와 줄 수를 맞추고, `전: … → 후: …` 줄은 `Before: … → After: …`로 쓴다. 화면 이름은 앱의 영어 문구(`js/i18n.js`의 `en`)를 그대로 쓴다. `en`이 없는 항목은 영어 화면에서 한국어로 보이고 `Korean only`가 붙는다. 새 태그는 `tags_en`에, 마일스톤은 `text_en`에, 프로젝트 설명은 `desc_en`에 영어를 넣는다. 원 커밋 메시지는 번역하지 않는다. 영어는 AI 번역이며 원어민 확인을 거치지 않았다는 문구가 영어 화면 아래에 나온다. 커밋 전에 `python -X utf8 check.py`로 빠진 영어와 줄 수를 확인한다.

`project`는 `aidpage` · `atlas` · `sim` 중 하나(`projects[]`에 이름·설명·색). 한 배포가 두 프로젝트에 걸치면 항목을 프로젝트별로 나눠 따로 적는다(같은 커밋을 양쪽에 적어도 됨). 주소 `?p=atlas`로 프로젝트 하나만 연다. 마일스톤에도 `project`.
