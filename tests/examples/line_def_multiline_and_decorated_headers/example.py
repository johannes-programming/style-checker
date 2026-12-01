__all__: list[str] = []
def outer():
    def inner():
        if (
            True
        ):
            pass
        @decorator
        def deeper(
            x,
        ):
            if x:
                pass
        @decorator
        class C:
            pass
