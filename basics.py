"""x = 5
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
"""

"""TASK TO PTACTICE
Coding task (student gradebook)
python
records = [
    ("Sara", "math", 91), ("Ali", "math", 0), ("Sara", "cs", 78),
    ("Ali", "cs", 66), ("Zoya", "math", 85), ("Sara", "math", 95),
]

Write these:

build(records): returns {name: {subject: score}}. A later score replaces an earlier one.
averages(book): returns {name: average} using a dict comprehension.
top(book, n=3): returns the top n names, highest average first.
subjects_all(book): returns the set of subjects every student has.
add_bonus(book, *names, points=5): returns a new gradebook with bonus points for those names, capped at 100. The original must not change.
make_counter(): returns a function that says how many times it has been called.

Then answer: what's the time cost of looking up one student's score, and why?"""

records = [
    ("Sara", "math", 91),
    ("Ali", "math", 0),
    ("Sara", "cs", 78),
    ("Ali", "cs", 66),
    ("Zoya", "math", 85),
    ("Sara", "math", 95),
]


"""def build(records):
    for name, subject, marks in records:
        print({name: {subject: marks}})


print(build(records))"""


"""def average(books):
    print({book[0]: book[2] for book in books})


average(records)


def build(records):
    book = {}
    for name, subject, score in records:  # unpack each tuple
        if name not in book:
            book[name] = {}
        book[name][subject] = score  # a later score overwrites
    return book


book = build(records)
print(book)


def averages(book):
    return {name: sum(marks.values()) / len(marks) for name, marks in book.items()}


avgs = averages(book)
print(avgs)


def make_counter():
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count

    return inner


c = make_counter()
print(c())
print(c())
"""


"""Given a string, return the first character that doesn't repeat. If there isn't one, return None.
"swiss" → "w"""


def uniqueChar(string):
    unique = {}
    for ch in string:
        unique[ch] = unique.get(ch, 0) + 1
    for ch in string:
        if unique[ch] == 1:
            return ch

    return None


print(uniqueChar("ooyeea"))
