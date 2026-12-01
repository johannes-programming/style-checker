__all__: list[str] = []
def outer():
    value = 1
    def inner(x):
        nonlocal value
        value = x
        assert x
        import math
        y = [i for i in range(x) if i]
        z = {i: i for i in y}
        w = {i for i in y}
        f = lambda i: i if i else 0
        return f(x), (i for i in z), w
    async def async_inner():
        await action()
        return [x async for x in stream if x]
    def generator():
        yield from range(3)
