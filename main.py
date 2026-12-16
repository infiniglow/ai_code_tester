from pathlib import Path
from agent.generator import generate_tests
from agent.executor import run_tests
from agent.analyzer import analyze_results

status_messages = {
    "passed": "Все тесты успешно пройдены!",
    "failed": "Один или несколько тестов не пройдены!",
    "timeout": "Время выполнения тестов истекло!",
    "interrupted": "Выполнение тестов было прервано!",
    "internal_error": "Внутренняя ошибка pytest!",
    "usage_error": "Ошибка использования pytest!",
    "no_tests": "Тесты не найдены!",
    "execution_error": "Не удалось запустить процесс тестирования!",
}


def main():
    workspace = Path(__file__).resolve().parent / "workspace"

    task_file = workspace / "task.txt"
    source_file = workspace / "source.py"

    # Чтение файла с описанием задачи
    try:
        task_description = task_file.read_text(encoding="utf-8").strip()
    except OSError as error:
        print(f"Не удалось прочитать файл с описанием задачи {task_file}: {error}")
        return

    # Чтение файла с исходным кодом
    try:
        source_code = source_file.read_text(encoding="utf-8").strip()
    except OSError as error:
        print(f"Не удалось прочитать файл с исходным кодом {source_file}: {error}")
        return

    # Проверка файла с описанием задачи
    if not task_description:
        print("Описание задачи отсутствует!")
        return

    # Проверка файла с исходным кодом
    if not source_code:
        print("Исходный код отсутствует!")
        return

    print("Входные данные успешно загружены!")

    # Генерация тестов
    print("\nГенерация тестов...")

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
    print("\nВыполнение тестов...")

    status, result = run_tests(test_file)

    # Вывод результатов запуска тестов (временная мера)
    print(status_messages.get(status, f"Неизвестный статус выполнения: {status}"))

    if result is not None:
        print("Код завершения:", result.returncode)
        print("Стандартный вывод:\n", result.stdout)
        if result.stderr:
            print("Стандартный поток ошибок:\n", result.stderr)

    # Формирование строки с результатами запуска тестов для LLM
    test_results = f"Статус выполнения: {status}\n"
    if result is not None:
        test_results += f"Код завершения: {result.returncode}\n"
        test_results += f"Вывод pytest:\n{result.stdout}\n"
        if result.stderr:
            test_results += f"Стандартный поток ошибок:\n{result.stderr}"
    elif status == "timeout":
        test_results += "Выполнение тестов прервано по тайм-ауту."
    else:
        test_results += "Не удалось запустить процесс тестирования."

    # Анализ результатов
    print("\nАнализ результатов тестирования...")

    try:
        report = analyze_results(task_description, source_code,
                                 tests, test_results)
    except RuntimeError as error:
        print("Не удалось проанализировать результаты:", error)
        return

    print(f"\nОтчёт анализа:\n{report}")

    # Сохранение отчёта
    report_file = workspace / "report.txt"

    try:
        report_file.write_text(report, encoding="utf-8")
        print("\nОтчёт сохранён в файл", report_file)

    except OSError as error:
        print("Не удалось сохранить отчёт:", error)


if __name__ == "__main__":
    main()
