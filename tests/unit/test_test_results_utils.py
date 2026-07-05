import pytest

from utils.test_results import count_tests_by_status, get_failed_test_names


@pytest.fixture
def test_results():
    return [
        {"name": "test_login", "status": "passed"},
        {"name": "test_payment", "status": "failed"},
        {"name": "test_logout", "status": "passed"},
        {"name": "test_promo_code", "status": "failed"},
        {"name": "test_registration", "status": "skipped"},
        {"name": "test_search", "status": "passed"},
    ]


@pytest.mark.unit
def test_count_tests_by_status(test_results):
    assert count_tests_by_status(test_results) == {"passed": 3, "failed": 2, "skipped": 1}


@pytest.mark.unit
def test_get_failed_test_names(test_results):
    assert get_failed_test_names(test_results) == ["test_payment", "test_promo_code"]
