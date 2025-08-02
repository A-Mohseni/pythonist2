def sigma(n):
    s=0
    for i in range(1,n+1):
        s+=i
    return s


def recursive_sigma(n):
    if n==1:
        return 1
    return recursive_sigma(n-1)+n


def inv(n):
    return int(str(n)[::-1]) 
print(inv(123456789))



def numsum(n):
    if n<10:
        return n
    s=0
    for i in str(n):
        s+=int(i)
    return numsum(s)
print(numsum(inv(123456789)))



for n in range(1,10000):
    i=inv(n)
    sigma_n=sigma(n)
    sigama_i=sigma(i)
    if numsum(sigma_n)!=numsum(sigama_i):
        print(n)