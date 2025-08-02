# فیبوناچی 


# def fibo(n):
#       if n<3:
#         return 1
#       return fibo(n-1)+fibo(n-2)


# for i in range(1,21):
#     print(i,fibo(i),sep='\t')




# فیبوناچی با سرعت و دقت بالاتر
d=dict()
def fibo(n):
      if n<3:
        return 1
      if n in d:
          return d[n]
      d[n]= fibo(n-1)+fibo(n-2)
      return d[n]

for i in range(1,999):
    print(i,fibo(i),sep='\t')
