'''
# class demo():
    def __init__(self,a,b):
        self.__a = a
        self._b = b
class demo1(demo):
    def output(self):
        print(self._b)
y=demo1(7,8)
y.output()   '''
def add(a,b):
    return a+b
print(add(2,3))
