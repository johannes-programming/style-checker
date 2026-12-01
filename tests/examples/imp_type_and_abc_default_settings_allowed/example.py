__all__: list[str] = ["f"]

from collections import abc
from typing import Any


def f(x: abc.Iterable[Any]) -> list[Any]:
    return list(x)
