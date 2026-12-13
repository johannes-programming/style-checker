__all__: list[str] = ["A", "B", "C", "D", "E", "F", "G", "Unused", "runtime"]

import typing as t
import typing_extensions as te
from typing import TypeAlias, TypeAlias as Unused
from typing_extensions import TypeAlias as TA, TypeAliasType

runtime: object

A: TypeAlias = int
B: t.TypeAlias = str
C: TA = float
D: te.TypeAlias = bytes
E: "TA" = bool
F = TypeAliasType("F", int)
G = te.TypeAliasType("G", str)
runtime = TypeAlias
