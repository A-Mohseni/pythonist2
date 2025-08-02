from math import sqrt
class point:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def __str__(self):
        return f'({self.x}),{self.y}'
    

class vector:
     def __init__(self,start,end):
         self.start=start
         self.end=end

     def __str__(self):
        return f'[{self.start}-->{self.end}]'

     def __add__(self,other):
        dx_self = self.end.x - self.start.x
        dy_self = self.end.y - self.start.y
        dx_other = other.end.x - other.start.x
        dy_other = other.end.y - other.start.y
        dx = dx_self + dx_other
        dy = dy_self + dy_other
        x_end = self.start.x + dx
        y_end = self.start.y + dy
        end = point(x_end, y_end)
        return vector(self.start, end)
     
     
     def __eq__(self, other):
        dx_self = self.end.x - self.start.x
        dy_self = self.end.y - self.start.y
        dx_other = other.end.x - other.start.x
        dy_other = other.end.y - other.start.y
        return {dx_self==dx_other} and {dy_self==dy_other}

      
     def __invert__(self):
         return vector(self.end,self.start)   

     def __sub__(self,other):
         return self + ~other
     
     def lenghts(self):
         dx=self.end.x - self.start.x
         dy=self.end.y - self.start.y
         return sqrt(dx**2+dy**2)
     

     @staticmethod
     def i():
         return vector(point(0,0),point(1,0))
     
     @classmethod 
     def j(cls):
         return cls(point(0,0),point(0,1))



# v1=vector(point(0,0),point(1,1))
# v2=vector(point(4,4),point(7,5))
# print(v1.lengts())



print(vector.i())
print(vector.j())