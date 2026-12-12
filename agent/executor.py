from subprocess import run, TimeoutExpired
from sys import executable


def run_tests(test_file):
    try:
        result = run(
            [executable, "-m", "pytest", test_file, "-v"],
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode == 0:
            return "passed", result

        return "failed", result

    except TimeoutExpired:
        return "timeout", None
