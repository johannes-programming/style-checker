__all__: list[str] = ["outer"]


def outer() -> int:
    def inner() -> int:
        if True:
            return 1
        return 0
    return inner()
