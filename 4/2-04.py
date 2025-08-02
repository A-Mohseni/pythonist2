from random import choice, randint

firstname = []
with open('first.txt','r',encoding='utf-8') as f:
    for line in f:
        name = line.strip()
        if name:
            firstname.append(name)

lastname = []
with open('last.txt', encoding='utf-8') as f:
    for line in f:
        name = line.strip()
        if name:
            lastname.append(name)

name = []
for i in range(10):
    first = choice(firstname)
    last = choice(lastname)
    scor = randint(60, 80) / 4
    s = f'{first},{last},{scor}'
    print(s)
    name.append(s)

with open('data.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(name))


 