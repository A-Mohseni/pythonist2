from random import randint

def my_rand(n) :
    for _ in range(n):
        yield randint(1,100)

for i in my_rand(20):
    print(i)


def read_text(filename):
    with open(filename, 'r') as f:
        for line in f:
            yield line.strip().split()

for  f,l in zip(read_txt('firstname.txt'),read_text('lastname.txt')):
    print(f,l)



