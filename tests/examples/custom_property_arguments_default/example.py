__all__: list[str] = ["C"]

from pydantic import computed_field
import sqlalchemy.ext.hybrid


class C:
    @computed_field
    def computed(self: "C") -> int:
        return 0

    @sqlalchemy.ext.hybrid.hybrid_property
    def hybrid(self: "C") -> int:
        return 0

    @computed_field
    def valid(self: "C", /) -> int:
        return 0

    @computed_field()
    def factory(self: "C") -> int:
        return 0

    @other.computed_field
    def unrelated(self: "C") -> int:
        return 0

    @unrelated_property
    def unrelated_suffix(self: "C") -> int:
        return 0

    @property
    def builtin(self: "C") -> int:
        return 0
