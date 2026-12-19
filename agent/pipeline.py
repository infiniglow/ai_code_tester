from importlib.util import find_spec

REQUIRED_DEPENDENCIES = {
    "dotenv": "python-dotenv",
    "openai": "openai",
    "pytest": "pytest"
}


def check_dependencies():
    missing = []

    for module, package in REQUIRED_DEPENDENCIES.items():
        if find_spec(module) is None:
            missing.append(package)

    return missing


def format_test_results(status, result):
    test_results = f"Статус выполнения: {status}\n"

    if result is not None:
        test_results += f"Код завершения: {result.returncode}\n"
        test_results += f"Вывод pytest:\n{result.stdout}\n"

        if result.stderr:
            test_results += f"Стандартный поток ошибок:\n{result.stderr}"
    elif status == "timeout":
        test_results += "Выполнение тестов прервано по тайм-ауту."
    elif status == "execution_error":
        test_results += "Не удалось запустить процесс тестирования."
    else:
        test_results += "Результат выполнения тестов отсутствует."

    return test_results


def run_pipeline(task_description, source_code, workspace, notify):
    from agent.analyzer import analyze_results
    from agent.executor import run_tests
    from agent.generator import generate_tests

    # Проверка наличия описания задачи
    if not task_description.strip():
        raise ValueError("Описание задачи отсутствует!")

    # Проверка наличия исходного кода
    if not source_code.strip():
        raise ValueError("Исходный код отсутствует!")

    # Создание рабочей директории
    try:
        workspace.mkdir(exist_ok=True)
    except OSError as error:
        raise OSError(
            f"Не удалось создать рабочую директорию {workspace}: {error}"
        ) from error

    task_file = workspace / "task.txt"
    source_file = workspace / "source.py"

    # Сохранение файла с описанием задачи
    try:
        task_file.write_text(task_description, encoding="utf-8")
    except OSError as error:
        raise OSError(
            f"Не удалось сохранить описание задачи в {task_file}: {error}"
        ) from error

    # Сохранение файла с исходным кодом
    try:
        source_file.write_text(source_code, encoding="utf-8")
    except OSError as error:
        raise OSError(
            f"Не удалось сохранить исходный код в {source_file}: {error}"
        ) from error

    # Генерация тестов
    notify("Генерация тестов...")

    try:
        tests = generate_tests(task_description, source_code)
    except RuntimeError as error:
        raise RuntimeError(
            f"Не удалось сгенерировать тесты: {error}"
        ) from error

    # Сохранение тестов
    test_file = workspace / "test_generated.py"

    try:
        test_file.write_text(tests, encoding="utf-8")
    except OSError as error:
        raise OSError(
            f"Не удалось сохранить тесты в {test_file}: {error}"
        ) from error

    notify(f"Тесты успешно сохранены в {test_file}")

    # Выполнение тестов
    notify("Выполнение тестов...")

    status, result = run_tests(test_file)

    # Формирование строки с результатами запуска тестов для LLM
    test_results = format_test_results(status, result)

    # Анализ результатов
    notify("Анализ результатов тестирования...")

    try:
        report = analyze_results(
            task_description,
            source_code,
            tests,
            test_results
        )
    except RuntimeError as error:
        raise RuntimeError(
            f"Не удалось проанализировать результаты: {error}"
        ) from error

    # Сохранение отчёта
    report_file = workspace / "report.txt"

    try:
        report_file.write_text(report, encoding="utf-8")
    except OSError as error:
        raise OSError(
            f"Не удалось сохранить отчёт: {error}"
        ) from error

    notify(f"Отчёт успешно сохранён в {report_file}")

    return tests, test_results, report
