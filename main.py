from pathlib import Path
from agent.generator import generate_tests
from agent.executor import run_tests
from agent.analyzer import analyze_results

task_description = """
Написать функцию divide(a, b), которая делит число a на число b.
Если b равен нулю, функция должна выбрасывать исключение ZeroDivisionError.
"""

status_messages = {
    "passed": "Все тесты успешно пройдены!",
    "failed": "Обнаружены ошибки в тестах!",
    "timeout": "Время выполнения тестов истекло!",
    "interrupted": "Выполнение тестов было прервано!",
    "internal_error": "Внутренняя ошибка pytest!",
    "usage_error": "Ошибка использования или сбора тестов в pytest!",
    "no_tests": "Тесты не найдены!",
}


def main():
    workspace = Path("workspace")
    source_file = workspace / "source.py"

    # Чтение файла с исходным кодом
    try:
        source_code = source_file.read_text(encoding="utf-8")
    except OSError as error:
        print(f"Не удалось прочитать исходный файл {source_file}: {error}")
        return

    # Генерация тестов
    try:
        tests = generate_tests(task_description, source_code)
    except RuntimeError as error:
        print("Не удалось сгенерировать тесты:", error)
        return

    # Сохранение тестов
    test_file = workspace / "test_generated.py"
    try:
        test_file.write_text(tests, encoding="utf-8")
    except OSError as error:
        print(f"Не удалось сохранить тесты в {test_file}: {error}")
        return

    print("Тесты успешно сохранены!")

    # Запуск тестов
    status, result = run_tests(test_file)

    # Вывод результатов запуска тестов (временная мера)
    print(status_messages.get(status, f"Неизвестный статус выполнения: {status}"))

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
        test_results += f"Код завершения: {result.returncode}\n"
        test_results += f"Вывод pytest:\n{result.stdout}\n"
        if result.stderr:
            test_results += f"Ошибки:\n{result.stderr}"
    else:
        test_results += "Выполнение тестов прервано по тайм-ауту."

    # Анализ результатов
    try:
        report = analyze_results(task_description, source_code,
                                 tests, test_results)
    except RuntimeError as error:
        print("Не удалось проанализировать результаты:", error)
        return

    print(f"\nОтчёт анализа:\n{report}")


if __name__ == "__main__":
    main()
