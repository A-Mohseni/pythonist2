class point:
    def __init__(self,x,y):
        self._x=x #weak data hiding
        self.__y=y #strong data hiding


    def __str__(self):
       return f'{self._x}.{self.__y}'


p=point(3,4)
# print(p._x)
# print(p.__y)
print(p)