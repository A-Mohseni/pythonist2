class point_2d:
    dim=2   #class atribute
    def __init__(self,x,y):
        self.x=x     #object aribute
        self.y=y     #object aribute 




class point_3d:
    dim = 3
    def __init__(self,x,y,z):
        self.x=x
        self.y=y  
        self.z=z

print(point_2d.dim)
p1=point_2d(3,4)
p2=point_3d(3,4,5)


print(point_3d.dim)
print(p2.x,p2.y,p2.z,'----',p2.dim)