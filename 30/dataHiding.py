class point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __str__(self):
        return f'({self.x},{self.y})'    
    



p=point(3,4)
print(p._x)
print(p._y)