from config import MAX_CHARS
from functions.get_file_content import get_file_content


def test():
    result = get_file_content("calculator", "lorem.txt")
    print('Result of get_file_content("calculator", "lorem.txt"):')
    if len(result) < MAX_CHARS:
        print(f"File length:{len(result)}")
    else:
        print(result[MAX_CHARS:])
    result = get_file_content("calculator", "main.py")
    print('Result of get_file_content("calculator", "main.py")')
    print(result)
    result = get_file_content("calculator", "pkg/calculator.py")
    print('Result of get_file_content("calculator", "pkg/calculator.py")')
    print(result)
    result = get_file_content("calculator", "/bin/cat")
    print('Result of get_file_content("calculator", "/bin/cat")')
    print(result)
    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print('Result of get_file_content("calculator", "pkg/does_not_exist.py")')
    print(result)


if __name__ == "__main__":
    test()
