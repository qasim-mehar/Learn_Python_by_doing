x = 5
x = "5"
print(x)
print(id(x))
print(type(x))
a = [1, 2]
b = [1, 2]
print(a == b)  # True  — same contents
print(a is b)  # False — two different list objects in memory

c = a
print(a is c)  # True  — same object, two names
# nuance
a = 2
b = 2
print(a is b)
