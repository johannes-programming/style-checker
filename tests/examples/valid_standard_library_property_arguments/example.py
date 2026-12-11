__all__: list[str] = ["C", "Choice"]

import abc
import enum
import types
from abc import abstractproperty
from types import DynamicClassAttribute


class C:
    @DynamicClassAttribute
    def dynamic(self: "C", /) -> int:
        return 0

    @types.DynamicClassAttribute
    def qualified_dynamic(self: "C", /) -> int:
        return 0

    @abstractproperty
    def abstract(self: "C", /) -> int:
        return 0

    @abc.abstractproperty
    def qualified_abstract(self: "C", /) -> int:
        return 0


class Choice(enum.Enum):
    A = 1

    @enum.property
    def label(self: "Choice", /) -> str:
        return self.name
