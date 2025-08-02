from random import uniform
from math import sqrt
from time import time
from multiprocessing import pool

n=10,0000,000

def point(_):
    x=uniform(-1,1)
    y=uniform(-1,1)
    d=sqrt(x**2+y**2)
    return d<=1
tick=time()

with pool(processes=1) as pool:
    args=(None,)*n
    r=pool.map(point,args)
tock=time()
t=tock-tick

p=4*sum(r)/n
print(p,t)
