__all__: list[str] = ["outer"]


def outer() -> int:
    def inner() -> int:
        return 1
    if True:
        return inner()
    return 0
