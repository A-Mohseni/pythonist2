# def add (a,b):
#     return a+b
# # print(add(3,4))

# def sub(a,b):
#     return a-b

# def mul(a,b):
#     return a*b


# def div(a,b):
#     return a/b


# def calc(a,b,f):
#     return f(a,b)

# print(calc(5,1,lambda a,b : a-b))
# print(calc(5,2,lambda a,b : a+b))
# print(calc(5,4,lambda a,b : a*b))


# z=lambda a,b: a+b
# print(z(3,4))


# x=9
# y=8
# print(add(x,y))



# L=[5,4,0,3,1,9,2,11,12]
# L=['ali','javad','arman','reza','sina']
# print(sorted(L))

L=[
dict(name='amin',lastname='javadi',age=20),
dict(name='javad',lastname='rezayi',age=18),
dict(name='reza',lastname='sinayi',age=22),
dict(name='mehdi',lastname='mehdizade',age=30),
dict(name='arman',lastname='amini',age=19),
dict(name='sina',lastname='armani',age=25),
]

# print(sorted(L,key=lambda x: x["lastname"]))
# L.sort(key=lambda x:x['age'])
# print(L)
print(min(L,key=lambda x: x['age']))
print(max(L,key=lambda x: x['age']))

