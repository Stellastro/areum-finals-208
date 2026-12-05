# STUDY ARCHIVE 사용 안내

별도 서버나 설치 없이 `index.html`을 브라우저에서 열 수 있는 정적 학습 사이트입니다. GitHub Pages에서 실행할 때도 HTML, CSS, JavaScript와 자료 파일만 필요합니다. JavaScript는 빈칸 채점과 애니메이션, 시험지 기능을 위해 필수입니다.

## 처음 실행하기

압축을 푼 뒤 `index.html`을 열어 보세요. 인공지능 기초의 자료는 기능 시연용 예시이며 실제 시험 범위를 반영한 것이 아닙니다. 다른 두 과목은 준비 중인 카드입니다.

## GitHub Pages에 올리기

1. GitHub에서 저장소를 만들고 이 폴더 **안의 파일들** (`index.html`, `style.css`, `app.js`, `data` 폴더)을 저장소에 업로드합니다. `index.html`이 저장소의 최상위에 있어야 합니다.
2. 저장소의 Settings → Pages에서 배포 원본을 브랜치로 설정하고, 업로드한 브랜치와 `/ (root)`를 선택하여 저장합니다.
3. 제공되는 주소에 접속합니다. 저장소 이름으로 된 하위 경로에서도 작동하도록 파일 경로를 상대 경로로 작성했습니다.

## 과목 내용 수정

`data/ai-basics.js`를 열어 `units` 배열의 단원별 제목, 설명, lessons, memory, questions를 수정합니다. 이 파일은 JSON이 아니라 편집할 수 있는 자바스크립트 자료 파일입니다. 작은따옴표나 따옴표, 쉼표, 대괄호가 짝을 이루도록 주의하세요. 파일 내부의 예시를 복사해 수정하면 쉽습니다.

- `lessons`: `title`, `body`, `type`을 작성합니다. 일반 설명은 `concept`, 예시 코드는 `code`와 `code` 필드, 탐색 시각화는 `graph`와 `algorithm` (`bfs` 또는 `dfs`)을 사용합니다. 그래프는 현재 A-B/C, B-D/E의 고정 예시입니다.
- `memory`: 한 문단의 `parts`에 일반 문장과 빈칸 객체를 순서대로 넣습니다. `type: 'text'`는 직접 입력, `type: 'select'`는 `options`에 있는 보기를 고르는 방식입니다. `answer`가 정답이고, 선택적으로 `accept: ['허용할 다른 답']`을 넣을 수 있습니다. 채점은 앞뒤 및 단어 사이 공백과 영문 대소문자를 무시합니다. `explanation`은 채점 후에 표시됩니다.
- `questions`: 한 단원에 정확히 **30개**를 넣어야 시험지 3회차를 생성할 수 있습니다. `id`, `question`, 다섯 개의 `choices`, 정답의 **0부터 시작하는** `answer` 번호, `explanation`, `difficulty`를 기입합니다. 난이도 값은 `하`, `중`, `상` 등을 일관되게 사용하세요. 같은 난이도 문제를 세 회차에 순서대로 최대한 고르게 배분하며, 각 회차에는 겹치지 않는 10문제가 들어갑니다. 보기 순서는 문제마다 회전합니다. 난이도 균형은 직접 기입한 값에 의존합니다.
- 예시에서는 샘플 데이터를 간결하게 쓰기 위해 `rows`에서 문제 목록을 만듭니다. 직접 문제 배열을 작성할 때는 `questions: [{id:'q1', question:'...', choices:['보기1','보기2','보기3','보기4','보기5'], answer:0, explanation:'해설', difficulty:'하'}, ...]` 형식으로 넣고, 파일 맨 아래의 예시 `rows`와 이를 변환하는 코드를 지우세요.

## 과목 추가

1. `data/subjects.js`의 `SUBJECTS` 배열에 기존 과목 항목을 참고해 고유한 `id`, `name`, `subtitle`, `icon`, `status:'ready'`를 넣습니다. 준비 중이라면 `status:'development'`로 지정합니다.
2. `data/ai-basics.js`를 복사하여 예를 들어 `data/math.js`를 만들고, `window.COURSES['ai-basics']`의 키를 새 과목의 `id`로 고친 후 자료를 교체합니다. 예시의 하단 `rows` 변환 코드도 해당 id로 바꾸거나 제거하세요.
3. `index.html`에서 `<script src="data/ai-basics.js"></script>` 아래에 `<script src="data/math.js"></script>`를 추가합니다. 반드시 `subjects.js` 뒤, `app.js` 앞에 위치해야 합니다.
4. 등록된 준비 중 과목을 실제 과목으로 바꿀 때도 같은 방법으로 id를 맞추고 상태를 `ready`로 바꾸세요.

## 참고

학습과 채점은 기기 안의 브라우저에서 이뤄지며, 입력이나 점수가 서버에 전송되지 않습니다. 새로고침하거나 과목/탭/단원을 이동하면 입력과 채점 결과는 저장되지 않습니다. 시험지 3개는 문제를 무작위로 새로 생성하는 방식이 아니라, 제공된 30개를 세 묶음으로 나누는 방식입니다. 실제 시험 범위와 정답 및 난이도는 자료를 작성할 때 반드시 점검하세요.
