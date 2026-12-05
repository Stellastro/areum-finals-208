# 프라하 — 시험공부 사이트 (v1.3)

설치와 별도 서버 없이 동작하는 HTML·CSS·JavaScript 정적 사이트입니다. `index.html`을 열어 사용하거나 GitHub Pages에 폴더 안의 모든 파일을 올리세요. 기존 배포 원본 폴더에 파일과 data 폴더를 함께 덮어쓴 뒤 배포 완료를 확인하고 Ctrl+F5로 새로고침하세요. 사이트 하단 v1.3으로 버전을 확인할 수 있습니다.

## 현재 자료

- 0. 코딩의 기초: 파이썬 코드의 구조와 기호, 리스트·딕셔너리·함수·메서드·인덱스·블록, 따라 쓰기, 개념 암기 2문단. 시험 문제는 없습니다.
- 1. 탐색 — 기초: 탐색과 트리, 3L/5L 물통 문제, 맹목적 탐색, DFS/스택과 BFS/큐, 정보 이용 탐색, BestFS/우선순위 큐와 A*, 비교표, 개념 암기 5문단.
- 시험 3개: BFS 10문항, DFS 10문항, BestFS/A* 비교 10문항. 각 시험의 맨 위에 보기 트리가 있습니다. 난이도 표기는 각 시험 하 4개, 중 4개, 상 2개이며, 상 문항도 기본 원리 적용 수준으로 구성했습니다.
- 예시 트리, 문항, 비유, 물통 해법은 이 사이트를 위해 작성한 자료입니다. 시중 교재나 실제 학교 시험 문제의 전재가 아닙니다. 수업 교재와 다른 용어·규칙이 있으면 수업 기준에 맞게 수정하세요.

## 자료와 기능 파일

- `data/subjects.js`: 과목 목록. 상태 ready는 학습 가능, development는 IN DEVELOPMENT입니다.
- `data/ai-basics.js`: 인공지능 기초의 0·1단원 내용, 암기 문단, 문제와 시험 구성, 보기 트리, 참고 출처.
- `learning.js`: 표·코드·물통·트리·애니메이션 표시.
- `search-engine.js`: 트리의 탐색 단계 생성. 학습 화면과 검증에서 사용하는 공통 로직입니다.
- `app.js`: 화면 이동, 과목·단원 선택, 암기와 시험 채점.
- `cradle.js`: 메인의 뉴턴의 요람. 끝 추를 잡아 놓거나 방향키/Space로 조작합니다.
- `style.css`: 화면 디자인.

## 학습 내용 추가

`data/ai-basics.js`의 `units` 배열에 새 단원을 추가하세요. 각 단원은 고유한 id, title, description, lessons, memory, questions를 갖습니다. `examDisabled: true`이면 시험 없는 단원이 됩니다.

lessons의 공통 필드는 title, body이며 bullets 배열로 설명을 추가할 수 있습니다.

- type: concept → 기본 문장.
- type: table → columns(열 제목), rows(행 배열).
- type: code → code에 예시 코드. 옆에 따라 쓰기 입력기가 표시됩니다.
- type: tree → model에 보기 트리의 키를 지정합니다.
- type: search → algorithm은 dfs, bfs, best, astar 중 하나. model로 트리를 지정합니다.
- type: water → 3L/5L 물통 예시 전용 시각화입니다.

models는 과목 최상위에 있습니다. nodes 항목에는 id, x, y를, edges 항목에는 from, to를 씁니다. 정보 이용 탐색에는 각 노드의 g와 h, 목표의 goal: true, 간선의 cost도 지정하세요. **현재 탐색 엔진은 노드마다 부모가 하나인 유한 트리를 대상으로 하며, 일반 그래프의 중복 경로 갱신/재확장 엔진이 아닙니다.** g는 자료의 해당 경로 누적 비용과 맞아야 합니다. 노드 위치는 기본 SVG의 600 너비에 맞춰 지정합니다. 정보 이용 트리는 높이 440입니다.

## 암기 문단 추가

memory에 parts와 explanation을 갖는 객체를 넣습니다. parts에는 문장 문자열과 빈칸 객체를 번갈아 넣으세요. 빈칸은 answer, type(text 또는 select), options(선택형 보기), accept(직접 입력에서 추가로 허용할 답)를 사용합니다. 채점은 공백 및 영문 대소문자를 무시합니다.

## 문제와 시험 구성

questions의 문제마다 id, question, choices(정확히 5개), answer(0부터 시작하는 정답 인덱스), explanation, difficulty(하/중/상)를 씁니다. 보기 순서는 표시할 때 회전되므로 정답 인덱스를 원자료의 보기 순서에 맞추세요.

이번 1단원의 papers는 시험을 직접 묶습니다. title, model, algorithm, questionIds(문제 id 10개)를 지정하세요. BFS와 DFS는 plain 트리, BestFS/A* 시험은 informed 트리를 사용합니다. 학습 화면의 탐색 순서와 시험의 가정이 일치해야 합니다. papers를 생략하면 정확히 30개 문제를 난이도별로 세 회차에 나누는 기본 모드를 사용합니다.

## 새 과목

subjects.js의 SUBJECTS에 고유한 과목 id와 이름 및 상태를 추가합니다. 새 자료 파일에서 `window.COURSES['새 id']`에 자료를 넣습니다. index.html에 새 자료 파일의 script를 추가하되 subjects.js 뒤, app.js 앞에 두세요. 과목 카드의 로고는 공통입니다.

## 탐색 규칙

방문은 대기 목록에서 꺼내 확인하는 때입니다. DFS는 오른쪽 자식부터 push하여 왼쪽을 먼저 방문하며, 스택은 오른쪽이 top입니다. BFS는 왼쪽부터 넣고 큐 왼쪽에서 꺼냅니다. BestFS는 탐욕적 탐색(h 최소), A*는 g+h 최소입니다. 동점은 h 최소, 다음은 노드 ID 사전순으로 처리합니다. 정보 이용 탐색에서는 목표를 생성할 때가 아니라 꺼낼 때 종료합니다. 이 예시의 T₁과 T₂는 다른 해답 경로 끝에 있는 목표들입니다.

## 참고

입력과 성적은 서버에 전송되지 않으며 새로고침하거나 화면을 이동하면 저장되지 않습니다. 작은 화면의 넓은 표와 트리는 가로로 스크롤할 수 있습니다. 코드 입력기에는 실행 기능이 없습니다. 예시 코드의 중복 방문 처리는 트리라는 전제 아래 생략되어 있습니다.

내용의 참고 출처는 과목 학습 화면 맨 아래에도 표시합니다. Python 공식 문서, UC Berkeley CS188, Poole & Mackworth의 공개 교재를 참고했습니다. 다음 업데이트 배포 시 index.html의 CSS/JavaScript 뒤 `?v=1.3`도 새 버전으로 바꾸어 캐시를 구분하세요.
