class point:
    def __init__(self,x,y):
        self._x=x
        self.__y=y


    @property
    def y(self):
        return self.__y
    
    
    @y.setter
    def y(self,value):
        try:
            self.__y = float(value)
            if self.__y ==int(self.__y):
                self.__y==int(self.__y)
        except;
            print('the value should be a float or an integer')


    def __str__(self):
        return f'({self._x}.{self.__y})'
    

p=point(3,4)    
print(p.y)
p.y='5'
print(p)