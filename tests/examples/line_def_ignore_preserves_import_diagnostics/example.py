__all__: list[str] = []
import typing
def outer():
    def inner():
        if True:
            pass
        from collections.abc import Iterable
