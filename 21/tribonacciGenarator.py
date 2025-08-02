def triboNacci(n):
    a,b,c=0,0,1
    for _ in range(n):
        yield a
        a,b,c = b,c,a+b+c


for i,val in enumerate(triboNacci(30),1):
    print(i,val,sep='\t')