# The Python Interview Field Guide

*Read it, predict the outputs, say the answers out loud.*

Every chapter gives you the idea, a **side note**, the **short version**, and the **interview questions**. For each question you get:

- **Real question:** what they are checking
- **Trap:** how they try to trip you
- **Say:** an answer you can speak

**Contents:** 1 Running Python · 2 Names and objects · 3 Mutability and copies · 4 Numbers and truth · 5 Control flow · 6 Strings · 7 Lists and slicing · 8 Dicts, sets, tuples · 9 Functions · 10 Scope and closures · 11 OOP · 12 Exceptions · 13 Files and `with` · 14 Modules and environments · 15 Iterators and generators · 16 Decorators · 17 Memory and concurrency · 18 Standard library · 19 Type hints and testing · 20 Big-O · 21 Coding patterns · 22 Cheat sheet

---

## 1. Running Python

```
app.py  →  bytecode  →  Python Virtual Machine runs it
```

Python first turns your file into **bytecode** (simple instructions), then a program called the **PVM** carries them out. The usual Python is **CPython**.

> **Side note:** a syntax error stops the file before line 1 runs. A runtime error waits until Python reaches that line.

**Short version:** compile to bytecode, then interpret.

**Q: Is Python compiled or interpreted?**
- Real question: do you know more than the label?
- Trap: the question offers only two choices.
- Say: "Both steps happen. CPython compiles to bytecode, and the virtual machine interprets it. We usually call it interpreted."

**Q: What is in `__pycache__`?**
- Say: "Cached bytecode (`.pyc`) of imported modules, so Python can skip recompiling."

---

## 2. Names and objects

A variable is a **name tag**, not a box.

```python
a = [1, 2]
b = a
c = [1, 2]
print(a == c, a is c, a is b)  # True False True
```

`==` asks "same value?". `is` asks "same object?". Think of identical twins: they look equal, but they are two people.

Python is **dynamically typed** (the object has the type, not the name) and **strongly typed** (`"5" + 5` fails).

> **Side note:** CPython reuses small integers (-5 to 256), so `is` can look correct on numbers by luck.

**Short version:** names point at objects. Use `is` for `None`.

**Q: `is` vs `==`?**
- Real question: do you understand identity?
- Trap: showing `a = 5; b = 5; a is b` is `True`.
- Say: "`==` compares values, `is` compares identity. Small ints are cached, which is an implementation detail, so I use `is` mainly for `None`."

---

## 3. Mutability and copies

| Cannot change (immutable) | Can change (mutable) |
|---|---|
| int, float, bool, str, tuple, None | list, dict, set |

```python
x = [1]
y = x
y += [2]  # changes the same list
y = y + [3]  # makes a NEW list
print(x, y)  # [1, 2] [1, 2, 3]
```

```python
import copy

a = [[0], [1]]
s = a.copy()  # shallow
d = copy.deepcopy(a)  # deep
a[0].append(9)
print(s[0], d[0])  # [0, 9] [0]
```

A shallow copy is a new shopping bag holding the **same** items.

> **Side note:** a tuple can hold a list, and that list can still change.

**Short version:** ask "did the name move, or did the object change?"

**Q: Shallow vs deep copy?**
- Real question: do you get nested references?
- Trap: a flat list, where both seem identical.
- Say: "Shallow copies only the outer container. Deep copy also copies what's inside, recursively."

---

## 4. Numbers and truth

```python
print(7 / 2, 7 // 2, 7 % 2)  # 3.5 3 1
print(-7 // 2, -7 % 2)  # -4 1
print(0.1 + 0.2 == 0.3)  # False
import math

print(math.isclose(0.1 + 0.2, 0.3))  # True
```

`//` rounds **down**, even for negatives. Floats are stored in binary, so 0.1 is only approximate. For money, use `decimal.Decimal`.

**Falsy:** `False`, `None`, zero, and empty things (`""`, `[]`, `{}`, `()`, `set()`).

```python
print(0 or "hi")  # hi
print(0 and "hi")  # 0
print([] or "" or "x")  # x
```

`or` returns the first truthy value, `and` the first falsy one; otherwise each returns the last.

> **Side note:** `"False"` and `[0]` are both truthy. They are not empty.

**Q: When is `if x:` wrong?**
- Real question: do you separate "empty" from "missing"?
- Trap: `x = 0` is a valid score.
- Say: "If zero or empty is valid, I write `if x is not None`."

---

## 5. Control flow

```python
for n in [2, 4, 6]:
    if n % 2:
        break
else:
    print("all even")  # runs because no break happened
```

Read a loop's `else` as **"no break"**. `range(2, 10, 2)` gives 2, 4, 6, 8 and creates numbers only when needed.

**Q: What does loop `else` do?**
- Trap: people think it runs when the loop is empty *only*, or after any loop.
- Say: "It runs when the loop finishes without `break`, including when there was nothing to loop over."

---

## 6. Strings

Strings are immutable, so every method hands back a **new** one.

```python
s = "  Hello World  "
print(s.strip().lower().split())  # ['hello', 'world']
print("-".join(["a", "b"]))  # a-b
name = "Sara"
print(f"Hi {name}, {2 + 3}")  # Hi Sara, 5
```

**Short version:** keep the result (`s = s.upper()`), and build big strings with `join`.

**Q: Why not `+=` in a loop?**
- Real question: do you understand immutability's cost?
- Say: "Each `+=` may create a new string, which can become O(n²). `join` builds it once."

---

## 7. Lists, slicing, comprehensions

Indexes point at the **gaps**:

```
 | p | y | t | h | o | n |
 0   1   2   3   4   5   6
```

```python
s = "python"
print(s[1:4], s[::2], s[::-1], s[2:100])  # yth pto nohtyp thon
```

```python
a = [1]
a.append([2, 3])
print(a)  # [1, [2, 3]]
b = [1]
b.extend([2, 3])
print(b)  # [1, 2, 3]
n = [3, 1, 2]
print(n.sort(), n)  # None [1, 2, 3]
print([x * x for x in range(5) if x % 2 == 0])  # [0, 4, 16]
```

```python
bad = [[0] * 2] * 2
bad[0][0] = 1
good = [[0] * 2 for _ in range(2)]
good[0][0] = 1
print(bad, good)  # [[1, 0], [1, 0]] [[1, 0], [0, 0]]
```

> **Side note:** slicing forgives out-of-range numbers. Indexing raises `IndexError`.

**Q: `sort()` vs `sorted()`?**
- Trap: `nums = nums.sort()`.
- Say: "`sort` changes the list and returns `None`. `sorted` returns a new list and accepts any iterable."

**Q: Why did every row of my grid change?**
- Say: "`*` repeated a reference to one inner list. A comprehension makes a new row each time."

---

## 8. Dicts, sets, tuples

A dict is a wall of lockers. The **hash** of a key tells Python which locker to open, so lookup is O(1) on average.

A key's hash must not change, so lists cannot be keys.

```python
d = {"a": 1}
print(d.get("z"), d.get("z", 0))  # None 0
print({1: "a", True: "b", 1.0: "c"})  # {1: 'c'}
print({1, 2} & {2, 3}, {1, 2} | {2, 3})  # {2} {1, 2, 3}
print(type({}), type(set()))  # <class 'dict'> <class 'set'>
print(type((5)), type((5,)))  # <class 'int'> <class 'tuple'>
```

> **Side note:** dicts keep insertion order (3.7+). Sets promise no order.

**Short version:** list to keep a sequence, tuple for a fixed record, dict to look up, set for uniqueness.

**Q: List vs tuple?**
- Real question: can you choose, not just define?
- Trap: "tuples are completely unchangeable".
- Say: "A list is mutable, for things like a cart. A tuple is immutable, for fixed records like coordinates, and can be a key if its contents are hashable."

**Q: Why is dict lookup fast?**
- Say: "It's a hash table: it jumps to a slot instead of scanning. Worst case is O(n) with many collisions."

---

## 9. Functions

```python
def f(a, b=2, *args, c=0, **kwargs):
    return a, b, args, c, kwargs


print(f(1, 3, 4, 5, c=6, d=7))  # (1, 3, (4, 5), 6, {'d': 7})
```

`*args` collects extra positions into a tuple, `**kwargs` extra names into a dict. No `return` means `None`.

```python
def add(item, box=[]):
    box.append(item)
    return box


a = add(1)
b = add(2, [])
c = add(3)
print(a, b, c)  # [1, 3] [2] [1, 3]
```

Defaults are built **once**, when `def` runs. Use `box=None`, then create the list inside.

**Q: Is Python pass-by-value or by reference?**
- Trap: both words are wrong on their own.
- Say: "Pass by object reference. Mutating the argument is visible to the caller. Rebinding the name isn't."

**Q: `print` vs `return`?**
- Say: "`print` shows a value. `return` gives it to the caller."

---

## 10. Scope and closures

Lookup order is **LEGB**: Local, Enclosing, Global, Built-in.

```python
x = 10


def k():
    try:
        print(x)
    except UnboundLocalError:
        print("x is local here")
    x = 5


k()  # x is local here
```

Assigning anywhere in a function makes the name local for the **whole** function.

```python
def counter():
    n = 0

    def step():
        nonlocal n
        n += 1
        return n

    return step


c = counter()
print(c(), c())  # 1 2
fs = [lambda: i for i in range(3)]
print([f() for f in fs])  # [2, 2, 2]
```

A **closure** is a function carrying a backpack of variables from where it was made.

**Q: Why all 2s?**
- Real question: do you know *when* names are looked up?
- Say: "The lambdas read `i` when called, not when created. `lambda i=i: i` captures each value."

---

## 11. OOP

A class is a blueprint; an object is the house. `self` is "this particular house".

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def __repr__(self):
        return f"{type(self).__name__}({self.name!r})"


class Dog(Animal):
    def speak(self):
        return "woof"


print(Dog("Rex"), Dog("Rex").speak())  # Dog('Rex') woof
```

```python
class Account:
    bank = "HBL"  # shared by all

    def __init__(self, bal):
        self._bal = bal  # one per object

    @property
    def balance(self):  # read like an attribute
        return self._bal

    @classmethod
    def empty(cls):  # gets the class
        return cls(0)

    @staticmethod
    def valid(x):  # gets neither
        return x >= 0


print(Account.empty().balance, Account.valid(-1))  # 0 False
```

The four pillars: **encapsulation** (bundle data and methods), **abstraction** (hide detail), **inheritance** (reuse a parent), **polymorphism** (same call, different behaviour).

With several parents, Python searches in the **MRO** (`ClassName.__mro__`), and `super()` follows it.

```python
from dataclasses import dataclass, field


@dataclass
class Cart:
    owner: str
    items: list = field(default_factory=list)


print(Cart("Ali") == Cart("Ali"))  # True
```

> **Side note:** `_name` is a polite "keep out". `__name` is renamed internally, not truly private.

**Q: `__str__` vs `__repr__`?**
- Say: "`__str__` is for users, `__repr__` is for developers. `print` uses `__str__` and falls back to `__repr__`."

**Q: Class vs instance variable?**
- Trap: a list defined on the class.
- Say: "Class variables are shared. A mutable one changed through one object shows in all."

---

## 12. Exceptions

```python
def f():
    try:
        int("x")
    except ValueError:
        print("C")
    else:
        print("D")
    finally:
        print("E")


f()  # C E
```

`else` means no error. `finally` means always.

```python
class LowBalance(Exception):
    pass


try:
    raise LowBalance("not enough")
except LowBalance as e:
    print(e)  # not enough
```

**Q: Why is bare `except:` bad?**
- Say: "It also catches things like Ctrl+C and hides bugs. I catch the specific error."

**Q: `try: return 1` with `finally: print("x")`?**
- Say: "`x` prints first, then the caller receives 1. A `return` inside `finally` would override it."

---

## 13. Files and `with`

```python
with open("notes.txt", "w") as f:
    f.write("one\ntwo\n")

with open("notes.txt") as f:
    for line in f:  # one line at a time
        print(line.strip())
```

`w` erases, `a` appends, `r` reads. `with` closes the file even if something crashes, like a door that shuts itself.

**Q: What is a context manager?**
- Say: "An object with `__enter__` and `__exit__`, used by `with` for setup and guaranteed cleanup."

**Q: How do you read a 10 GB file?**
- Trap: `f.read()` loads it all.
- Say: "Loop over the file, line by line, or read fixed-size chunks."

---

## 14. Modules and environments

A **module** is a `.py` file. A **package** is a folder of modules.

```python
def main():
    print("run directly")


if __name__ == "__main__":
    main()
```

A **virtual environment** gives each project its own libraries: `python -m venv .venv`, activate it, then `pip install`.

**Q: What is `if __name__ == "__main__"` for?**
- Say: "That code runs when the file is executed, not when it's imported."

---

## 15. Iterators and generators

A `for` loop calls `iter()`, then `next()` until `StopIteration`. `yield` hands out a value and **pauses** the function.

```python
def gen():
    yield 1
    yield 2
    yield 3


g = gen()
print(next(g))  # 1
print(list(g))  # [2, 3]
print(list(g))  # []
```

A generator is a tissue box: once a tissue is out, it's gone.

**Q: Generator vs list?**
- Real question: memory and laziness.
- Trap: looping the generator twice.
- Say: "A list holds everything. A generator makes one value at a time, uses little memory, and can be consumed once."

---

## 16. Decorators

**Take a function, wrap it, return the wrapper.**

```python
import functools


def log(fn):
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        print("calling", fn.__name__)
        return fn(*args, **kwargs)

    return wrapper


@log  # add = log(add)
def add(a, b):
    return a + b


print(add(2, 3))  # calling add, then 5
```

**Q: What is a decorator?**
- Trap: forgetting to return the result, so you get `None`.
- Say: "A function that takes a function and returns a new one with extra behaviour, without editing the original. I'd use it for logging, timing or auth."

---

## 17. Memory and concurrency

CPython counts references; at zero, the object is freed. A **garbage collector** handles cycles.

The **GIL** is one kitchen knife shared by many cooks: in standard CPython, one thread runs Python code at a time. Newer versions offer an optional free-threaded build.

| Work | Use |
|---|---|
| Waiting (network, disk) | threads or `asyncio` |
| Heavy pure-Python calculation | `multiprocessing` |

```python
import asyncio


async def fetch(x):
    await asyncio.sleep(0.1)
    return x


async def main():
    print(await asyncio.gather(fetch(1), fetch(2)))  # [1, 2]


asyncio.run(main())
```

> **Side note:** the GIL doesn't make `count += 1` safe across threads. Use a `Lock`.

**Q: Does the GIL make threads useless?**
- Trap: saying yes.
- Say: "No. It's released while waiting on I/O, so threads help there. For CPU work I use processes."

---

## 18. Standard library favourites

```python
from collections import Counter, defaultdict, deque
import heapq

print(Counter("banana").most_common(1))  # [('a', 3)]
g = defaultdict(list)
g["x"].append(1)
print(dict(g))  # {'x': [1]}
q = deque([1, 2])
print(q.popleft())  # 1
h = [5, 1, 4]
heapq.heapify(h)
print(heapq.heappop(h))  # 1

for i, (a, b) in enumerate(zip("ab", "cd")):
    print(i, a, b)
```

**Q: Why `deque` for a queue?**
- Say: "`popleft` is O(1). `list.pop(0)` is O(n) because everything shifts."

---

## 19. Type hints and testing

```python
def total(prices: list[float]) -> float:
    return sum(prices)


def test_total():
    assert total([1.0, 2.0]) == 3.0


test_total()
```

**Q: Do type hints stop wrong types at runtime?**
- Say: "No. Python doesn't enforce them. Tools like mypy check them beforehand."

**Q: How do you test your code?**
- Say: "Small tests with pytest: a normal case, an empty case and an edge case."

---

## 20. Big-O in plain words

It says how work grows as input grows.

| Big-O | Feels like |
|---|---|
| O(1) | open one locker |
| O(log n) | halve the phone book each time |
| O(n) | check everyone once |
| O(n log n) | good sorting |
| O(n²) | everyone shakes hands with everyone |

Loops **one after another** add (still O(n)). Loops **inside** each other multiply (O(n²)).

**Q: Cost of your solution?**
- Trap: a hidden loop such as `in` on a list, or `count()` inside a loop.
- Say: time, then space, then why.

---

## 21. Coding patterns

| Clue in the question | Pattern |
|---|---|
| seen before, pairs, counts | dict or set |
| palindrome, sorted list | two pointers |
| longest substring or subarray | sliding window |
| brackets, undo | stack |
| sorted search | binary search |
| tree, grid, shortest steps | DFS or BFS |

```python
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i


def is_pal(s):
    return s == s[::-1]


def longest_unique(s):
    seen, left, best = {}, 0, 0
    for right, ch in enumerate(s):
        if ch in seen and seen[ch] >= left:
            left = seen[ch] + 1
        seen[ch] = right
        best = max(best, right - left + 1)
    return best


def valid(s):
    pairs, st = {")": "(", "]": "[", "}": "{"}, []
    for ch in s:
        if ch in "([{":
            st.append(ch)
        elif ch in pairs:
            if not st or st.pop() != pairs[ch]:
                return False
    return not st


def binary_search(a, t):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == t:
            return mid
        if a[mid] < t:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


from collections import deque


def bfs(graph, start):
    seen, q, order = {start}, deque([start]), []
    while q:
        node = q.popleft()
        order.append(node)
        for nxt in graph[node]:
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return order


assert two_sum([2, 7, 11], 9) == [0, 1]
assert longest_unique("abcabcbb") == 3
assert valid("([])") and not valid("(]")
assert binary_search([1, 3, 5], 5) == 2
assert bfs({1: [2, 3], 2: [], 3: []}, 1) == [1, 2, 3]
```

**How to talk through any problem**
1. Repeat it in your words.
2. Ask: empty input? duplicates?
3. Work one example by hand.
4. Name the simple solution and its cost.
5. Improve it, write it, trace it.

> **Side note:** stuck? Say what you're thinking. A silent candidate gives the interviewer nothing to help with.

---

## 22. Cheat sheet

- Names point at objects. Assignment never copies.
- `==` value, `is` identity.
- `//` floors. Floats are approximate.
- Slice stop is excluded.
- `sort()` returns `None`.
- `{}` is a dict. `(5,)` is a tuple.
- Never default to `[]`.
- LEGB; assigning makes a name local.
- `else`: no error, or no break. `finally`: always.
- Generators run once.
- I/O: threads or async. CPU: processes.
- Say the pattern, the code, then the cost.

**Last tip:** reading feels like learning. Writing from a blank page *is* learning. Close this and code `two_sum`.