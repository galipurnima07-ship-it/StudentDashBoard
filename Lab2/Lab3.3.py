def numbers():
    yield 1
    yield 2
    yield 3

g = numbers()

print(list(g))
print(list(g))