from ast import parse

from agent.llm import send_request

MAX_RETRIES = 2


def clean_response(response):
    response = response.strip()

    if response.startswith("```"):
        lines = response.splitlines()
        lines = lines[1:]

        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]

        response = "\n".join(lines).strip()

    return response


def build_prompt(task_description, source_code, syntax_error):
    prompt = f"""
Ты — опытный Python-разработчик и специалист по тестированию.
Твоя задача — написать автоматические тесты для предоставленного Python-кода.

Описание задачи:
{task_description}

Исходный код:
{source_code}

Требования:
1. Используй библиотеку pytest.
2. Проверяй корректные входные данные.
3. Проверяй граничные случаи.
4. Проверяй обработку некорректных входных данных.
5. Не копируй и не реализуй проверяемые функции.
6. Считай, что исходный код находится в файле source.py.
7. Импортируй необходимые функции из source.py.
8. Верни только исполняемый Python-код тестов, без пояснений и Markdown-блоков.
"""

    if syntax_error:
        prompt += f"""
Предыдущая попытка содержала синтаксическую ошибку:
{syntax_error}

Исправь синтаксис и верни только валидный Python-код тестов.
"""

    return prompt


def generate_tests(task_description, source_code):
    syntax_error = None

    for attempt in range(MAX_RETRIES + 1):
        print(f"Попытка генерации {attempt + 1}/{MAX_RETRIES + 1}...")

        prompt = build_prompt(task_description, source_code, syntax_error)

        response = send_request(prompt)
        response = clean_response(response)

        if not response:
            syntax_error = "Сгенерирован пустой код тестов!"
            print(syntax_error)
            continue

        try:
            parse(response)
            return response
        except SyntaxError as error:
            syntax_error = f"{error.msg} (строка {error.lineno})"
            print(f"Синтаксическая ошибка: {syntax_error}")

    raise RuntimeError(
        "Не удалось сгенерировать синтаксически корректные тесты "
        f"после {MAX_RETRIES + 1} попыток: {syntax_error}"
    )
