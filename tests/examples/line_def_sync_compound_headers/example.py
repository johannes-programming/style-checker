__all__: list[str] = []
def outer():
    def inner():
        if True:
            pass
        elif False:
            pass
        else:
            pass
        for x in ():
            pass
        else:
            pass
        while False:
            pass
        else:
            pass
        with manager():
            pass
        try:
            pass
        except ValueError:
            pass
        else:
            pass
        finally:
            pass
        try:
            pass
        except* ValueError:
            pass
        match x:
            case 1:
                pass
            case _:
                pass
        class C:
            pass
        def deeper():
            pass
        async def async_deeper():
            pass
