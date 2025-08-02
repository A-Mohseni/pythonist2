def fibo(n):
    a,b=0,1
    for i in range(n):
      yield b
      a,b=b,a+b


for i,val in (enumerate(fibo(30),1)):
    print(i,val,sep='\t')
