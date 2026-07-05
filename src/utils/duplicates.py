from collections import Counter
from typing import Iterable, TypeVar

T = TypeVar("T")


def find_duplicates(items: Iterable[T]) -> list[T]:
    """Return unique items that occur more than once."""
    counts = Counter(items)
    return sorted([item for item, count in counts.items() if count > 1])
