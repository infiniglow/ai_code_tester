from pathlib import Path

from agent.llm import send_request

PROMPT_FILE = (
        Path(__file__).resolve().parent.parent
        / "prompts"
        / "analyzer.txt"
)


def load_prompt():
    try:
        return PROMPT_FILE.read_text(encoding="utf-8")
    except OSError as error:
        raise RuntimeError(
            f"Не удалось прочитать файл с промптом {PROMPT_FILE}: {error}"
        ) from error


def analyze_results(task_description, source_code, tests, test_results):
    prompt = load_prompt()

    prompt = prompt.replace("$task_description", task_description)
    prompt = prompt.replace("$source_code", source_code)
    prompt = prompt.replace("$tests", tests)
    prompt = prompt.replace("$test_results", test_results)

    response = send_request(prompt)

    if not response or not response.strip():
        raise RuntimeError("LLM вернула пустой аналитический отчёт!")

    return response
