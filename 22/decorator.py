
def dec(func):
    def inner(a,b):
        if b==0:
            print('oops! we can not divide a number by zero') 
        else:
            c=func(a,b)
            print(f'{a}/{b}={c}')
    return inner

@dec
def div(a,b):
    return a/b


    
print(div(3,0))