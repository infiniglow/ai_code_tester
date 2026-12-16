from pathlib import Path
from subprocess import TimeoutExpired, run
from sys import executable

EXECUTION_TIMEOUT = 30

EXIT_CODES = {
    0: "passed",
    1: "failed",
    2: "interrupted",
    3: "internal_error",
    4: "usage_error",
    5: "no_tests"
}


def run_tests(test_file):
    test_file = Path(test_file).resolve()
    workspace = test_file.parent

    try:
        result = run(
            [executable, "-m", "pytest", str(test_file), "-v"],
            capture_output=True,
            text=True,
            timeout=EXECUTION_TIMEOUT,
            cwd=workspace
        )

        status = EXIT_CODES.get(
            result.returncode,
            f"unknown_code_{result.returncode}"
        )

        return status, result
    except TimeoutExpired:
        print(
            f"Время выполнения тестов превысило "
            f"{EXECUTION_TIMEOUT} секунд!"
        )
        return "timeout", None
    except OSError as error:
        print("Не удалось запустить pytest:", error)
        return "execution_error", None
