# 할 일 관리 프로그램
# 할 일은 todos.json 파일에 저장되어 프로그램을 껐다 켜도 남아 있습니다.

import json
from pathlib import Path

from rich.console import Console
from rich.table import Table
from rich.text import Text

# 저장 파일의 위치입니다. main.py와 같은 폴더에 만듭니다.
TODO_FILE = Path(__file__).parent / "todos.json"

# 표와 색을 화면에 그려 주는 rich의 도구입니다.
console = Console()


def load_todos():
    """파일에서 할 일 목록을 불러옵니다. 파일이 없으면 빈 목록을 돌려줍니다."""
    if not TODO_FILE.exists():
        return []

    # 파일의 글자(JSON)를 파이썬 목록으로 바꿉니다.
    return json.loads(TODO_FILE.read_text(encoding="utf-8"))


def save_todos(todos):
    """할 일 목록을 파일에 저장합니다."""
    # ensure_ascii=False는 한글을 그대로 저장하고, indent=2는 보기 좋게 줄을 나눕니다.
    text = json.dumps(todos, ensure_ascii=False, indent=2)
    TODO_FILE.write_text(text, encoding="utf-8")


def show_menu():
    """메뉴를 화면에 보여 줍니다."""
    print()
    print("=== 할 일 관리 ===")
    print("1. 목록 보기")
    print("2. 추가")
    print("3. 완료")
    print("4. 삭제")
    print("5. 종료")
    print("6. 검색")


def show_todos(todos, keyword=""):
    """할 일 목록을 표로 보여 줍니다. 검색어(keyword)를 주면 제목에 검색어가 있는 것만 보여 줍니다."""
    # 목록이 비어 있으면 안내만 하고 끝냅니다.
    if not todos:
        print("할 일이 없습니다.")
        return

    # 표를 만들고 세로 칸(열)을 세 개 추가합니다.
    table = Table(title="할 일 목록")
    table.add_column("번호", justify="right")
    table.add_column("상태", justify="center", no_wrap=True)
    table.add_column("할 일")

    # enumerate는 목록을 하나씩 꺼내면서 번호도 같이 붙여 줍니다. (1번부터 시작)
    for number, todo in enumerate(todos, start=1):
        # 제목에 검색어가 없으면 건너뜁니다. 검색어가 빈 글자면 모두 보여 줍니다.
        # lower()로 둘 다 소문자로 바꿔서 영어 대소문자를 구분하지 않습니다.
        # 건너뛰어도 번호는 원래 목록의 번호 그대로입니다.
        if keyword.lower() not in todo["title"].lower():
            continue

        # 완료한 일의 상태는 초록색으로 표시합니다.
        if todo["done"]:
            status = Text("완료", style="green")
        else:
            status = Text("미완료")

        # rich는 [red] 같은 글자를 색 명령으로 읽습니다.
        # Text로 감싸면 제목에 대괄호가 있어도 적은 그대로 보입니다.
        table.add_row(str(number), status, Text(todo["title"]))

    # 표에 한 줄도 없으면 검색어와 맞는 할 일이 없다는 뜻입니다.
    if table.row_count == 0:
        print(f"'{keyword}'이(가) 들어간 할 일이 없습니다.")
        return

    console.print(table)


def add_todo(todos):
    """새 할 일을 추가합니다."""
    # strip()은 앞뒤의 빈칸을 없애 줍니다.
    title = input("할 일 제목: ").strip()

    if not title:
        print("제목을 입력해 주세요.")
        return

    # 할 일 하나는 제목(title)과 완료 여부(done)로 이루어집니다.
    todos.append({"title": title, "done": False})
    save_todos(todos)
    print(f"'{title}'을(를) 추가했습니다.")


def choose_todo(todos, message):
    """번호를 입력받아 목록에서의 위치를 돌려줍니다. 고르지 못하면 None을 돌려줍니다."""
    show_todos(todos)

    # 고를 할 일이 없으면 번호를 묻지 않습니다.
    if not todos:
        return None

    try:
        # 입력값은 글자이므로 int()로 숫자로 바꿉니다.
        number = int(input(message))
    except ValueError:
        # 숫자로 바꿀 수 없는 글자를 입력한 경우입니다.
        print("숫자를 입력해 주세요.")
        return None

    if number < 1 or number > len(todos):
        print("목록에 없는 번호입니다.")
        return None

    # 화면의 번호는 1부터, 파이썬 목록의 위치는 0부터 시작하므로 1을 뺍니다.
    return number - 1


def complete_todo(todos):
    """할 일을 완료로 표시합니다."""
    index = choose_todo(todos, "완료할 번호: ")
    if index is None:
        return

    todos[index]["done"] = True
    save_todos(todos)
    print(f"'{todos[index]['title']}'을(를) 완료했습니다.")


def delete_todo(todos):
    """할 일을 목록에서 삭제합니다."""
    index = choose_todo(todos, "삭제할 번호: ")
    if index is None:
        return

    # pop은 목록에서 하나를 빼내면서 그 값을 돌려줍니다.
    removed = todos.pop(index)
    save_todos(todos)
    print(f"'{removed['title']}'을(를) 삭제했습니다.")


def search_todos(todos):
    """검색어를 입력받아 제목에 검색어가 들어간 할 일만 보여 줍니다."""
    keyword = input("검색어: ").strip()

    if not keyword:
        print("검색어를 입력해 주세요.")
        return

    show_todos(todos, keyword)


def main():
    # 저장해 둔 할 일을 불러옵니다. 파일이 없으면 빈 목록으로 시작합니다.
    todos = load_todos()

    # 5번을 고를 때까지 계속 반복합니다.
    while True:
        show_menu()
        choice = input("번호를 고르세요: ").strip()

        if choice == "1":
            show_todos(todos)
        elif choice == "2":
            add_todo(todos)
        elif choice == "3":
            complete_todo(todos)
        elif choice == "4":
            delete_todo(todos)
        elif choice == "5":
            print("프로그램을 종료합니다.")
            break  # 반복을 멈춥니다.
        elif choice == "6":
            search_todos(todos)
        else:
            print("1부터 6까지의 번호를 입력해 주세요.")


# 이 파일을 직접 실행했을 때만 main()을 시작합니다.
if __name__ == "__main__":
    main()
