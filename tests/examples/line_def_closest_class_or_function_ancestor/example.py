__all__: list[str] = []
def outer():
    class C:
        def method(self, /):
            if True:
                pass
            def inner():
                if True:
                    pass
                class D:
                    def method(self, /):
                        if True:
                            pass
                        def deepest():
                            while False:
                                pass
class E:
    def method(self, /):
        def local():
            for x in ():
                pass
        class F:
            def method(self, /):
                with manager():
                    pass
