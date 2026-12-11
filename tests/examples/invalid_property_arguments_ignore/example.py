__all__: list[str] = ["C", "outside"]

import builtins
import functools
from functools import cached_property


def identity(value: object) -> object:
    return value


class C:
    @property
    def value(self: "C") -> int:
        return 0

    @value.getter
    def value(self: "C") -> int:
        return 0

    @value.setter
    def value(self: "C", /, value: int) -> None:
        pass

    @value.deleter
    def value(self: "C") -> None:
        pass

    @cached_property
    def cached(self: "C") -> int:
        return 0

    @functools.cached_property
    def qualified_cached(self: "C", /, *, extra: int) -> int:
        return extra

    @builtins.property
    @identity
    def qualified(self: "C") -> int:
        return 0

    @identity
    @property
    async def asynchronous(self: "C") -> int:
        return 0

    @property
    def variadic(self: "C", /, *args: int) -> int:
        return 0

    @property
    def keyword_variadic(self: "C", /, **kwargs: int) -> int:
        return 0

    @property
    def keyword_only(*, self: "C") -> int:
        return 0

    @property
    def mixed(
        self: "C", /, extra: int = 0,
        *, z: int, a: int, **kwargs: int,
    ) -> int:
        return extra

    @property
    def multiline(
        self: "C",
    ) -> int:
        return 0

    @property
    def missing_annotation(self) -> int:
        return 0


@cached_property
def outside(instance: object) -> int:
    return 0
