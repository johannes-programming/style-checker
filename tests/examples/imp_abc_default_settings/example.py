__all__: list[str] = ["f"]

from collections.abc import Iterable


def f(x: Iterable[int]) -> list[int]:
    return list(x)
