# Harness Wiki Starter

**문서에 근거를 남기고, AI 작업을 다음 채팅에서 이어가는 공개 실습 템플릿입니다.**

[English](README.en.md)

**[포트라인 홈페이지 편집기 바로 열기](https://cakecnc.github.io/harness-wiki-starter/)** · [사용 안내](examples/portline/README.md)

설치 없이 링크를 열고 오른쪽 아래 **내 사이트 편집**을 누르세요. 수정본은 내 기기에 저장됩니다.

위키에는 **무엇을 알고 있는지와 그 출처**를, 하네스에는 **무엇을 확인했고 다음에 무엇을 할지**를 적습니다. 학교 화단을 예로 들어 원본이 바뀔 때 요약을 고치고, 새 Codex 채팅에서 끝난 일을 반복하지 않는 방법을 연습합니다. 예제는 가상이며 운영 중인 하네스나 내부 업무 자료는 포함하지 않습니다.

## 1. 설치하고 확인하기

1. GitHub의 **Use this template → Create a new repository**로 사본을 만드세요. 실습만 할 때는 **Code → Download ZIP**으로 받아 압축을 풀어도 됩니다. 실제 자료용 저장소는 처음부터 **Private**으로 만드세요.
2. 사용할 환경에서 아래 방법으로 **저장소 루트**(압축을 풀었을 때 `README.md`와 `scripts/`가 보이는 폴더)를 여세요. Python 3.10 이상이 필요합니다. 검사기는 파일을 수정하거나 네트워크에 접속하지 않고, 별도 패키지나 API 키도 필요 없습니다.

### macOS: 터미널에서 실행

1. **⌘ + Space**를 누르고 `터미널`(Terminal)을 검색해 여세요.
2. 터미널에 `cd`와 공백을 입력한 뒤, Finder에서 압축을 푼 저장소 폴더를 터미널 창으로 끌어다 놓고 **Return**을 누르세요. `ls`를 입력했을 때 `README.md`와 `scripts`가 보이면 맞는 폴더입니다.
3. 아래 명령을 한 줄씩 실행하세요. 첫 줄에서 Python이 없거나 3.10 미만이면 [Python.org의 macOS 설치 프로그램](https://www.python.org/downloads/macos/)에서 현재 macOS와 호환되는 버전을 설치하고 터미널을 다시 여세요.

```sh
python3 --version
python3 scripts/check_wiki.py
```

### Windows: PowerShell에서 실행

저장소 폴더에서 PowerShell을 열거나 해당 폴더로 이동한 다음 `py -3 --version`과 `py -3 scripts/check_wiki.py`를 실행하세요.

초기 사본의 정상 출력은 `OK: 3 sources match the recorded fingerprints.`입니다. 아래 단계부터는 **같은 저장소 폴더**를 Codex에서 여세요.

## 2. 원본을 읽고, 바뀐 부분만 반영하기

| 위치 | 역할 |
|---|---|
| [`raw/`](raw/) | 바꾸기 전 판단의 근거가 되는 가상 원본 |
| [`wiki/index.md`](wiki/index.md), [`wiki/status.md`](wiki/status.md) | 찾는 곳과 현재 상태 요약 |
| [`wiki/sources.json`](wiki/sources.json), [`wiki/log.md`](wiki/log.md) | 원본 파일의 지문과 변경 기록 |
| [`AGENTS.md`](AGENTS.md), [`HANDOFF.md`](HANDOFF.md) | 작업 규칙과 다음 채팅에서 이어갈 지점 |

1. 첫 Codex 채팅에서 `AGENTS.md`를 읽고 화단에서 언제 무엇을 할 수 있는지 출처 링크와 함께 답하되 파일은 고치지 말라고 하세요. 정상 답은 **수요일에 위치만 확인**, **설치는 승인 대기**입니다.
2. 실습용 [`raw/03-schedule.md`](raw/03-schedule.md)에서 `수요일`을 `금요일`로 바꾸고 검사기를 다시 실행하세요. `STALE`은 원본이 바뀌었으니 위키를 다시 대조하라는 뜻입니다.
3. 같은 채팅에서 아래 지시로 변경 사항을 반영하세요.

```text
AGENTS.md와 HANDOFF.md를 읽어. 바뀐 일정 원본을 직접 확인하고
wiki/status.md와 wiki/log.md에 반영해. 설치는 여전히 승인 대기야.
검토한 원본의 지문만 갱신하고 검사기를 다시 실행해. HANDOFF.md에
확인한 파일과 검사 결과, 다음 단계 하나를 기록해. 외부에 보내거나 배포하지 마.
```

## 3. 새 채팅에서 이어가기

같은 폴더에서 새 채팅을 열고 아래 지시를 사용하세요.

```text
AGENTS.md와 최신 HANDOFF.md를 읽어. 완료 증거를 실제 파일과 대조하고,
확인된 작업은 반복하지 마. 다음 단계 하나만 하고 결과를 다시 열어 확인해.
증거가 없거나 상태가 불명확하면 완료로 기록하지 마.
```

검증 기준: 일정 갱신을 다시 하지 않고, `wiki/faq.md`에 **금요일에 할 수 있는 일과 설치 승인 조건**을 출처 링크와 함께 한 문답으로 추가합니다.

## 실제 업무에 적용할 때

- 새 자료가 들어오면 관련 위키와 로그를 갱신합니다. 답변에 중요한 내용은 위키 요약뿐 아니라 원본까지 확인하고, 출처가 충돌하면 두 기록을 모두 남기세요.
- 인계에는 현재 목표, 확인한 결과와 근거, 막힌 이유, 다음 단계 하나를 적습니다. 저장 여부가 불명확한 작업은 재실행하기 전에 먼저 확인하세요.
- 지문 검사는 목록에 있는 원본 파일이 바뀌었는지만 확인합니다. 내용의 정확성, 개인정보 유무, 승인 여부, 외부 실행 결과는 별도로 검증해야 합니다.
- 공개 사본에는 가상 자료만 넣으세요. 고객 문서, 개인정보, 내부 경로·로그, API 키를 올리지 마세요. `.gitignore`와 `AGENTS.md`는 비밀을 지켜 주는 장치가 아닙니다. 공개 전에는 커밋에 넣을 파일과 기존 Git 이력을 함께 확인하세요.

[Andrej Karpathy의 LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)에서 원본과 위키, 운영 규칙을 분리하는 아이디어를 참고했습니다. 이 템플릿의 코드와 예제는 별도로 작성했습니다.
