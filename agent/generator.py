from ast import parse
from pathlib import Path

from agent.llm import send_request

MAX_RETRIES = 2

PROMPT_FILE = (
        Path(__file__).resolve().parent.parent
        / "prompts"
        / "generator.txt"
)


def load_prompt():
    try:
        return PROMPT_FILE.read_text(encoding="utf-8")
    except OSError as error:
        raise RuntimeError(
            f"Не удалось прочитать файл с промптом {PROMPT_FILE}: {error}"
        ) from error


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
    prompt = load_prompt()

    prompt = prompt.replace("$task_description", task_description)
    prompt = prompt.replace("$source_code", source_code)

    if syntax_error:
        prompt += f"""

ОШИБКА ПРЕДЫДУЩЕЙ ПОПЫТКИ

Предыдущий вариант тестов содержал синтаксическую
ошибку:

{syntax_error}

Исправь обнаруженную проблему и заново верни
полный исполняемый Python-код тестов.

Не ограничивайся отдельным исправленным фрагментом.
Соблюдай все требования основного задания.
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
