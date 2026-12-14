from pathlib import Path
from agent.generator import generate_tests
from agent.executor import run_tests
from agent.analyzer import analyze_results

task_description = """
Написать функцию divide(a, b), которая делит число a на число b.
Если b равен нулю, функция должна выбрасывать исключение ZeroDivisionError.
"""


def main():
    workspace = Path("workspace")
    source_code = (workspace / "source.py").read_text(encoding="utf-8")

    # Генерация тестов
    try:
        tests = generate_tests(task_description, source_code)
    except RuntimeError as error:
        print("Не удалось сгенерировать тесты:", error)
        return

    # Сохранение тестов
    test_file = workspace / "test_generated.py"
    test_file.write_text(tests, encoding="utf-8")
    print("Тесты успешно сохранены!")

    # Запуск тестов
    status, result = run_tests(test_file)

    # Вывод результатов запуска тестов (временная мера)
    if status == "passed":
        print("Все тесты успешно пройдены!")
    elif status == "failed":
        print("Обнаружены ошибки в тестах!")
    elif status == "timeout":
        print("Время выполнения тестов истекло!")

    if result is not None:
        print("Код завершения:", result.returncode)
        print("Стандартный вывод:\n", result.stdout)
        if result.stderr:
            print("Ошибки:", result.stderr)
        else:
            print("Ошибок нет!")

    # Формирование строки с результатами запуска тестов для LLM
    test_results = f"Статус выполнения: {status}\n"
    if result is not None:
        test_results += f"Вывод pytest:\n{result.stdout}\n"
        if result.stderr:
            test_results += f"Ошибки:\n{result.stderr}"
    else:
        test_results += "Выполнение тестов прервано по тайм-ауту."

    try:
        report = analyze_results(task_description, source_code,
                                 tests, test_results)
    except RuntimeError as error:
        print("Не удалось проанализировать результаты:", error)
        return

    print(f"\nОтчёт анализа:\n{report}")


if __name__ == "__main__":
    main()
