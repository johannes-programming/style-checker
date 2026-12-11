__all__: list[str] = ["C", "outside"]

import builtins
import functools
from functools import cached_property


def identity(value: object) -> object:
    return value


class C:
    @property
    def value(self: "C", /) -> int:
        return 0

    @value.getter
    def value(self: "C", /) -> int:
        return 1

    @value.setter
    def value(self: "C", value: int, /) -> None:
        pass

    @value.deleter
    def value(self: "C", /) -> None:
        pass

    @cached_property
    def cached(self: "C", /) -> int:
        return 0

    @functools.cached_property
    def qualified_cached(self: "C", /) -> int:
        return 0

    @builtins.property
    @identity
    def qualified(self: "C", /) -> int:
        return 0

    @property
    async def asynchronous(self: "C", /) -> int:
        return 0

    @property
    def defaults(self: "C", extra: int = 0, /) -> int:
        return extra

    @property
    def no_parameters() -> int:
        return 0

    def ordinary(self: "C", /, value: int, *, other: int) -> None:
        pass

    @staticmethod
    def static(value: int, *, other: int) -> None:
        pass

    @identity
    def decorated(value: int, *, other: int) -> None:
        pass


@cached_property
def outside(instance: object, /) -> int:
    return 0
