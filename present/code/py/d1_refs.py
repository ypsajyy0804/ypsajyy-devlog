data = [1, 2]
alias = data
copy1 = data.copy()
alias.append(3)
copy1.append(4)
print(data)
print(alias)
print(copy1)

print(id(data) == id(alias))
print(id(data) == id(copy1))

def mutate(xs):
    xs.append(99)

def rebind(xs):
    xs = [0]

data = [1, 2, 3]

rebind(data)

print(data)

mutate(data)

print(data)
