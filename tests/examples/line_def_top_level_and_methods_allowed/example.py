__all__: list[str] = ["C", "f", "g"]
def f() -> None:
    if True:
        pass
async def g() -> None:
    while False:
        pass
class C:
    def method(self, /) -> None:
        for x in ():
            pass
    async def async_method(self, /) -> None:
        if True:
            pass
