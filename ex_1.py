class Test:
    a = 3
    b = 4

    def __new__(cls, *args, **kwargs):
        print("Перед созданием класса")
        return super().__new__(cls)

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def get_values(self):
        return self.x, self.y

    def __del__(self):
        print("Object is deleted")

    def __getattribute__(self, item):
        print("Hello")
        return object.__getattribute__(self, item)

    def __setattr__(self, key, value):
        print("Goodbye")
        return object.__setattr__(self, key, value)

    def __getattr__(self, item):
        print("Incorrect attribute")
        return False

    def __delattr__(self, item):
        return object.__delattr__(self, item)

    def __call__(self, *args, **kwargs):
        return str(args[0]) + str(self.a) + str(self.b)

    @property
    def x(self):
        return self.x

    @x.setter
    def x(self, x):
        self.x = x

    @x.deleter
    def x(self):
        del self.x


c = Test(2, 4)

a = c("Hello")

print(a)

# print(c.get_values())
#
# a = c.a
# print(a)