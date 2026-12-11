# vibe-todo

터미널에서 메뉴 번호를 골라 쓰는 간단한 할 일 관리 프로그램입니다. 파이썬으로 만들었고, 할 일은 파일에 저장되어 프로그램을 껐다 켜도 남아 있습니다.

## 기능

| 번호 | 메뉴 | 설명 |
|---|---|---|
| 1 | 목록 보기 | 할 일의 번호, 상태, 제목을 표로 보여 줍니다. 완료한 일은 상태가 초록색입니다. |
| 2 | 추가 | 제목을 입력해 새 할 일을 추가합니다. |
| 3 | 완료 | 번호를 골라 완료로 표시합니다. |
| 4 | 삭제 | 번호를 골라 삭제합니다. |
| 5 | 종료 | 프로그램을 끝냅니다. |
| 6 | 검색 | 제목에 검색어가 들어간 할 일만 보여 줍니다. 영어 대소문자는 구분하지 않습니다. |

## 설치

### 1. uv 설치

[uv](https://docs.astral.sh/uv/)는 파이썬과 필요한 패키지를 대신 설치해 주는 도구입니다. 이미 있다면 건너뛰세요.

Windows (PowerShell):

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

macOS / Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

설치한 뒤에는 터미널을 닫았다가 다시 열어 주세요.

### 2. 프로그램 내려받기

[Git](https://git-scm.com/)이 필요합니다.

```bash
git clone https://github.com/eomjinyoung/vibe-todo.git
cd vibe-todo
```

### 3. 필요한 패키지 설치

```bash
uv sync
```

이 프로그램에는 파이썬 3.15 이상이 필요합니다. 컴퓨터에 없으면 uv가 자동으로 내려받습니다.

## 실행

`vibe-todo` 폴더에서 아래 명령을 실행합니다.

```bash
uv run main.py
```

그러면 메뉴가 나타납니다. 원하는 번호를 입력하고 Enter를 누르세요.

```text
=== 할 일 관리 ===
1. 목록 보기
2. 추가
3. 완료
4. 삭제
5. 종료
6. 검색
번호를 고르세요:
```

## 할 일이 저장되는 곳

할 일은 `main.py`와 같은 폴더의 `todos.json`에 저장됩니다. 이 파일은 할 일을 처음 추가할 때 자동으로 만들어지며, Git에는 올라가지 않습니다.
