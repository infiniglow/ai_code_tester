from subprocess import run, TimeoutExpired
from sys import executable

exit_codes = {
    0: "passed",
    1: "failed",
    2: "interrupted",
    3: "internal_error",
    4: "usage_error",
    5: "no_tests",
}


def run_tests(test_file):
    try:
        result = run(
            [executable, "-m", "pytest", test_file, "-v"],
            capture_output=True,
            text=True,
            timeout=30
        )

        status = exit_codes.get(result.returncode, f"unknown_code_{result.returncode}")
        return status, result

    except TimeoutExpired:
        return "timeout", None
