import pytest

from utils.duplicates import find_duplicates


@pytest.mark.unit
@pytest.mark.parametrize(
    "items, expected",
    [
        ([101, 102, 103, 102, 104, 101, 105], [101, 102]),
        ([1, 1, 1, 2, 3, 3], [1, 3]),
        ([1, 2, 3], []),
        ([], []),
    ],
)
def test_find_duplicates(items, expected):
    assert find_duplicates(items) == expected
