from collections import Counter
from typing import Iterable


def count_tests_by_status(test_results: Iterable[dict[str, str]]) -> dict[str, int]:
    """Return amount of tests grouped by status."""
    return dict(Counter(result["status"] for result in test_results))


def get_failed_test_names(test_results: Iterable[dict[str, str]]) -> list[str]:
    """Return names of failed tests only."""
    return [result["name"] for result in test_results if result.get("status") == "failed"]
