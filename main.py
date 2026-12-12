from pathlib import Path
from agent.generator import generate_tests
from agent.executor import run_tests

task_description = """
Написать функцию divide(a, b), которая делит число a на число b.
Если b равен нулю, функция должна выбрасывать исключение ZeroDivisionError.
"""

workspace = Path("workspace")
source_code = (workspace / "source.py").read_text(encoding="utf-8")

try:
    tests = generate_tests(task_description, source_code)

    test_file = workspace / "test_generated.py"
    test_file.write_text(tests, encoding="utf-8")

    print("Тесты успешно сохранены!")

    status, result = run_tests("workspace/test_generated.py")

    if status == "passed":
        print("Все тесты успешно пройдены!")
    elif status == "failed":
        print("Обнаружены ошибки в тестах!")
    elif status == "timeout":
        print("Время выполнения тестов истекло!")

    if result is not None:
        print("Код завершения:", result.returncode)
        print("Стандартный вывод:", result.stdout, sep="\n")
        if result.stderr:
            print("Ошибки:", result.stderr)
        else:
            print("Ошибок нет!")

except RuntimeError as error:
    print("Не удалось сгенерировать тесты:", error)
