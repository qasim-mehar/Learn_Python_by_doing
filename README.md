# Python Interview Notes  From Zero to Interview Ready

**Read once. Understand forever. That is the entire goal of this file.**

These notes take you from "I barely know Python" to "I can sit in a Python interview and stay calm"  in 13 lessons. The method never changes: start from what the machine actually does, and build upward. No fact ever appears without the reason underneath it. That reason is the difference between memorizing and understanding, and interviews are designed to detect which one you did.

## How to read these notes

1. **Read in order.** Each lesson stands on the previous one.
2. **Predict before you peek.** Every code block shows its output as a comment. Cover the comment with your hand, predict the output, then check. A wrong prediction is not a failure  it IS the training.
3. **Say the 30-Second Summary out loud.** If you can say it without looking, you own the lesson.
4. **Study the Interview Room last.** It shows the real questions, the trap hidden inside each one, what the interviewer is actually testing, and the answer that scores.

**Callouts you will see:**

- **SIDE NOTE**  extra depth that makes you sound senior. Not required to pass, great to know.
- **TRAP ALERT**  the exact spot where interviewers catch people. Slow down here.
- **The 30-Second Summary**  the entire lesson compressed into one paragraph.
- **The Interview Room**  real questions, the trick, the intention, and a strong answer.

## The journey

| # | Lesson | Why interviewers care |
|---|---|---|
| 1 | What Python is, compiler vs interpreter | Tests whether you understand the tool at all |
| 2 | Variables, objects, mutability, `==` vs `is` | The #1 source of trick questions |
| 3 | Operators, control flow, truthiness | Small questions, endless traps |
| 4 | Strings and lists  slicing, copy vs alias, comprehensions | The most-asked syntax of all |
| 5 | Tuples, dicts, sets  and dict internals | "Why are dict keys hashable?" |
| 6 | Functions I  arguments, scope (LEGB), closures | The mutable default argument trap |
| 7 | Functions II  decorators, lambda | Asked in nearly every interview |
| 8 | OOP I  classes, `self`, inheritance, magic methods | The core of OOP rounds |
| 9 | OOP II  property, classmethod, abstract classes, dataclasses | The follow-up OOP questions |
| 10 | Exceptions, files, and context managers | "Why use `with`?" |
| 11 | Iterators, generators, modules, imports | Generators = favorite senior question |
| 12 | Grab bag  GIL, shallow vs deep copy, PEP 8, gotchas | The final polish questions |
| 13 | Rapid-fire drill | Test yourself the night before |

---

# Lesson 1  What Python Is, and How It Actually Runs

## 1.1 The machine understands exactly one language

A CPU  the chip inside your computer  understands only **machine code**: raw numbers like `10110000 01100001`. It does not know Python. It does not know English. So there is always a gap:

> You write human-readable code → something must translate it → the CPU runs it.

Every programming language is defined by *how* it crosses that gap. That is the whole compiler-vs-interpreter story.

## 1.2 Compiler vs interpreter  the book analogy

Imagine translating a book from English to French.

- **A compiler** translates the *whole book first*, hands you the finished French book, and leaves. You then read it as fast as you want, with no translator in the room. Translation happened once, in bulk, *before* anyone reads.
- **An interpreter** sits next to you *while you read*. You point at a sentence, it translates that one sentence on the spot, you read it, then the next. No finished French book ever exists; translation happens line by line, *at read time*.

Mapped onto code:

| | Compiler | Interpreter |
|---|---|---|
| Translates | the whole program, before running | one instruction at a time, during running |
| Output | a separate executable file (like `.exe`) | no separate file; runs directly |
| Run-time speed | fast (translation already done) | slower (translating as it goes) |
| Errors | reported all at once, up front | surface one at a time, line by line |
| Examples | C, C++, Go, Rust | Python, JavaScript, Ruby |

One-line answer to memorize: **a compiler translates everything upfront into machine code; an interpreter translates and executes line by line at runtime.**

## 1.3 So which one is Python? (The answer that separates candidates)

**Python is an interpreted language  but that alone is a half-truth.** The full story has three steps:

1. You write `x = 5 + 3` and run it.
2. Python **compiles** your source into **bytecode**  a compact, lower-level set of instructions. You have seen these before: they are the `.pyc` files in `__pycache__` folders.
3. The **Python Virtual Machine (PVM)**  the interpreter  reads that bytecode and executes it, instruction by instruction, on your CPU.

So Python does a *tiny compilation* (source → bytecode), then *interprets* the result (bytecode → actual execution). The translation to machine code never fully happens ahead of time; it happens live inside the PVM. That is why we call Python "interpreted."

**SIDE NOTE:** Why bother with bytecode at all? Compiling is slow, so Python caches it  that is exactly what `.pyc` files are for. Next time you run the same file, Python skips recompiling and jumps straight to the PVM.

The interview sentence: **"Python compiles to bytecode, which the Python Virtual Machine interprets  so we call it an interpreted language."** That one sentence proves you understand it instead of memorizing a label.

## 1.4 What Python actually is  the official description, decoded

Python is a **high-level, general-purpose, dynamically typed, interpreted** language, created by Guido van Rossum, first released in 1991. Every word is an interview question:

- **High-level**  you say *what* you want, not *how* the machine should do it. `sort(my_list)`; you never touch memory addresses.
- **General-purpose**  not locked to one domain: web backends, data science, automation, AI, scripting. Same language everywhere.
- **Dynamically typed**  the variable has no fixed type; the *value* does. `x = 5` then `x = "hello"` is perfectly legal. Types are checked at runtime, not before.
- **Interpreted**  bytecode + PVM, as above.
- **Strongly typed**  a classic trap (details below): Python is *dynamic* (when types are checked) but *strong* (they ARE enforced). `"5" + 5` raises `TypeError`  Python refuses to guess.

## 1.5 The moving parts you must be able to name

1. **Source code**  your `.py` file, human-readable.
2. **Lexer / Parser**  Python breaks the code into tokens, then checks it against grammar rules. A `SyntaxError` comes from here, *before anything runs*.
3. **Bytecode**  the compiled intermediate instructions (`.pyc`).
4. **PVM**  the loop that executes bytecode.
5. **CPython**  the *default implementation* of Python, written in C. When someone says "Python," they mean CPython 99% of the time.

**TRAP ALERT:** CPython is not Cython. **CPython** = the standard Python interpreter, written in C. **Cython** = a separate superset language that lets you write C-extensions with Python-like syntax. Mixing these two up is an instant red flag in an interview.

**SIDE NOTE:** Other implementations exist: **PyPy** (adds a JIT compiler  it compiles hot bytecode to machine code *while running*, making it much faster), **Jython** (Python running on the Java Virtual Machine), **IronPython** (Python on .NET). Saying "CPython is one implementation among several" is senior-level calm.

**SIDE NOTE:** "Why is Python slow compared to C?"  three honest reasons: it interprets bytecode line by line instead of running native machine code; it is dynamically typed, so it cannot optimize ahead of time the way C can; and (Lesson 12) the GIL limits CPU parallelism. But heavy libraries like NumPy are C under the hood  so "Python is slow" mostly means "the Python layer is thin glue on top of fast C."

### The 30-Second Summary

> Python is a high-level, general-purpose, dynamically-and-strongly-typed language. You write source code; CPython compiles it to bytecode; the Python Virtual Machine interprets that bytecode instruction by instruction. That makes Python *interpreted*  slower at runtime than compiled languages, but far faster to write and read, which is why it dominates both industry and interviews.

### The Interview Room

**Q1. "Is Python compiled or interpreted?"**

- **The trick:** It sounds like a yes/no question. It is not. People who answer only "interpreted!" get a polite nod and a mental note: *surface learner*.
- **What they're really testing:** Do you know the two-stage pipeline, or just a label?
- **Strong answer:** "Both, technically. CPython compiles source code to bytecode, and the Python Virtual Machine then interprets that bytecode. So we call Python an interpreted language, but a small compilation step exists  that's where `.pyc` files come from."

**Q2. "What is CPython? Is it different from Python? And is it the same as Cython?"**

- **The trick:** Two nearly identical names, completely different things. Saying "same thing" for CPython and Cython is the trap.
- **What they're really testing:** Whether you know Python is a *language specification* that can have multiple implementations.
- **Strong answer:** "Python is the language; CPython is its reference implementation, written in C  the one you download from python.org. Cython is a different thing entirely: a superset language for writing C extensions. Other implementations include PyPy, which has a JIT compiler."

**Q3. "Why is Python slower than C or Java?"**

- **The trick:** They want to see if you get defensive or analytical.
- **What they're really testing:** Can you explain the *cost* of dynamic typing and interpretation  and the tradeoff?
- **Strong answer:** "Python interprets bytecode line by line and checks types at runtime, so it can't pre-optimize the way C does. In exchange, you get enormous developer speed. And in practice, performance-critical code uses C underneath  that's NumPy's whole design."

**Q4. "What are `.pyc` files and `__pycache__`?"**

- **What they're really testing:** Do you connect bytecode to something you've actually seen on disk?
- **Strong answer:** "They're cached bytecode. Compiling source to bytecode is slow, so Python stores it and reuses it on the next run instead of recompiling."

**Q5. "What happens the moment you run a `.py` file?"**

- **The trick:** Most people can only say "it runs."
- **Strong answer:** "The lexer and parser first check grammar and raise SyntaxError if anything is malformed. Then the code is compiled to bytecode, and the PVM executes it top to bottom."

---
# Lesson 2  Variables, Objects, and the "Everything is an Object" Idea

The last lesson covered how Python *runs*. This one covers how Python *stores*  the topic every interviewer opens with.

## 2.1 A variable is not a box  it is a label

In C or Java, a variable is a **box**: `int x` creates a box that can only ever hold integers. In Python, a variable is a **name tag pointing at an object**.

When you write:

```python
x = 5
```

three things happen, in this order:

1. Python creates the **object** `5` somewhere in memory.
2. That object carries its own metadata: its type (`int`), its value, and a reference count (more on that below).
3. Python attaches the **name** `x` to that object.

So the type lives with the **object**, not with the variable. That is exactly what "dynamically typed" means:

```python
x = 5  # x points at an int object
x = "hello"  # x now points at a str object  perfectly legal
```

No box changed type. One label simply moved from one object to another object.

## 2.2 Proof you can run yourself: `id()` and `type()`

```python
x = 10
print(type(x))  # <class 'int'>      the object's type
print(id(x))  # 140711...          the object's memory address (unique identity)

y = x
print(id(y))  # SAME number  y points at the SAME object as x
```

`y = x` copies **nothing**. It creates a second label on the same object. Burn this in  it explains almost every "weird Python behavior" question that follows.

## 2.3 The core data types

| Type | Example | Mutable? | Notes |
|---|---|---|---|
| `int` | `5` | No | Arbitrary size  never overflows |
| `float` | `3.14` | No | Floating point has rounding errors (Lesson 3) |
| `str` | `"hi"` | No | Ordered sequence of characters |
| `bool` | `True` | No | Subclass of `int`: `True == 1`, `False == 0` |
| `list` | `[1, 2, 3]` | **Yes** | Ordered, changeable, duplicates allowed |
| `tuple` | `(1, 2, 3)` | No | Ordered, frozen, duplicates allowed |
| `dict` | `{"a": 1}` | **Yes** | Key→value pairs; keys must be hashable |
| `set` | `{1, 2, 3}` | **Yes** | Unordered, unique items only |

**Mutable vs immutable in one line:** *mutable* objects can be changed in place (`my_list.append(4)`); *immutable* objects can never change  any "change" creates a brand-new object elsewhere.

## 2.4 The interview classic  why does `a` change?

```python
a = [1, 2, 3]
b = a  # a second label on the SAME list object
b.append(4)
print(a)  # [1, 2, 3, 4]   ← a changed too!
```

Both labels point at the **same mutable object**. Editing through one label is visible through the other. Now the follow-up trap:

```python
a = [1, 2]
b = a
b = [9, 9]  # REBINDING: b now points at a NEW object
print(a)  # [1, 2]   ← unchanged
```

The rule to say out loud: **assignment (`=`) rebinds a name; methods like `.append()` mutate the object.** Which of the two happened determines the result. (How to actually copy a list: Lesson 4.)

## 2.5 Everything is an object

In Python, literally every value is an object: numbers, strings, functions, classes  even the types themselves (`type(5)` is `int`, and `type(int)` is `type`; types are objects too). Every object carries:

- **type**  what it can do
- **value**  its actual data
- **identity**  its memory address (`id(x)`)
- **reference count**  how many names point at it

That last one is the heart of **memory management**: when the reference count hits zero  no names left pointing at the object  Python frees the memory automatically. You never call `free()` or `delete`.

**Interview answer for "how does Python manage memory?":** **"Reference counting inside CPython, plus a cycle detector for objects that reference each other in a loop."**

**SIDE NOTE:** Two objects can reference each other (`a.b = b; b.a = a`) so their refcounts never hit zero  that is a *cycle*, and the `gc` module's cycle detector cleans those up periodically. Saying "refcounting plus a cycle detector" is the complete answer; adding the cycle *example* makes it sound lived-in.

## 2.6 `is` vs `==`  asked in almost every interview

- `==` compares **values**  do these two objects hold the same data?
- `is` compares **identity**  are these two names pointing at the *same object*?

```python
a = [1, 2]
b = [1, 2]
print(a == b)  # True    same contents
print(a is b)  # False   two different list objects in memory

c = a
print(a is c)  # True    same object, two names
```

**TRAP ALERT:** small integers (-5 to 256) are *cached* by CPython, so `a = 5; b = 5; a is b` returns `True` even though you "created two objects." Never rely on this  use `is` only for `None` checks: `if x is None`. An interviewer asking "does `257 is 257` return True?" is fishing for exactly this detail.

### The 30-Second Summary

> In Python, a variable is a name bound to an object, and every value is an object carrying its own type, value, identity, and reference count. That is why Python is dynamically typed  the type lives with the object, not the name. Mutable objects (list, dict, set) change in place; immutable ones (int, float, str, bool, tuple) never do  "changing" them creates a new object. `==` compares values; `is` compares identity. Memory is freed by reference counting, so two labels on one mutable object means changes through one name show through the other.

### The Interview Room

**Q1. "What actually happens when you write `x = 5`?"**

- **The trick:** Sounds trivial. It is not.
- **What they're really testing:** Whether you can narrate the object-name model instead of "5 goes into x."
- **Strong answer:** "Python creates an int object 5 with a type, value, id, and refcount, then binds the name x to it in the current namespace. x itself holds nothing  it's just a reference."

**Q2. "Is Python pass-by-value or pass-by-reference?"**

- **The trick:** The binary framing is a trap  the correct answer is "neither."
- **What they're really testing:** Do you understand the difference between *rebinding a name* and *mutating an object*?
- **Strong answer:** "Neither. Python passes object references  sometimes called pass-by-object or pass-by-assignment. Inside a function, mutating the object (append) is visible outside; rebinding the parameter (`x = [9]`) is not. If I pass a list and append, the caller sees it; if I pass an int and reassign, the caller doesn't."

**Q3. "What's the difference between `==` and `is`?"**

- **The trick:** People say "equal vs identical" and stop. The follow-up  "so why does `a = 256; b = 256; a is b` come out True, but `257` might not?"  is where people fall.
- **Strong answer:** "`==` compares values by calling `__eq__`; `is` compares identity  same object in memory. Use `is` only for None (and True/False). The 256 case is CPython's small-int cache  an implementation detail you should never rely on."

**Q4. "Why does mutability matter? Give a real consequence."**

- **What they're really testing:** Can you connect the concept to behavior, not just recite the table?
- **Strong answer:** "Two names on one mutable list: `b = a; b.append(4)` changes `a` too, because there's only one object. Immutable objects can't do this  'modifying' a string always makes a new object. Also, only hashable (generally immutable) things can be dict keys  that's Lesson 5."

**Q5. "How does garbage collection work in Python?"**

- **The trick:** Saying "garbage collector" alone is the shallow answer.
- **Strong answer:** "CPython primarily uses reference counting  when an object's refcount hits zero, it's freed immediately. Cycles would leak under pure refcounting, so a cyclic garbage collector handles those. That's why you rarely think about memory in Python."

**Q6. "What's the output  and why?"**

```python
a = (1, 2)
b = a
b += (3,)
print(a)
```

- **The trap:** "It's an append-like change, so `a` becomes `(1, 2, 3)`, right?" No. Tuples are immutable  `+=` on a tuple *creates a new tuple and rebinds b*. `a` stays `(1, 2)`.
- **What they're really testing:** Whether the mutable/immutable line lives in your fingertips, not just your notes.

---
# Lesson 3  Operators, Control Flow, and Truthiness: The Trap Zone

## 3.1 Arithmetic operators  plus the three everyone forgets

```python
7 / 2  # 3.5    true division, ALWAYS returns a float
7 // 2  # 3      floor division, drops the decimal
7 % 2  # 1      modulus, the remainder
2**3  # 8      exponent (not ^  ^ does NOT mean power in Python)
```

The interview details:

- **`/` vs `//`**: even `6 / 2` gives `3.0`, not `3`. `/` *always* produces a float.
- **Negative floor division floors, it does not truncate:** `-7 // 2` is `-4`, not `-3`. It rounds *toward negative infinity*. Same logic for `%`: `-7 % 2` is `1`, not `-1`  the result keeps the sign of the divisor.
- **`0.1 + 0.2 != 0.3`**  `0.1 + 0.2 == 0.3` is `False`, because binary cannot represent most decimals exactly (it's the IEEE 754 format every language uses). Practical fix: `round(0.1 + 0.2, 10) == 0.3`, or the `decimal` module for money.
- **No `++` or `--` in Python.** `x++` is a `SyntaxError`. Use `x += 1`.

## 3.2 Comparison and logic operators  the rules that hide the traps

Chained comparisons  Python lets you write math the way math is written:

```python
1 < x < 10  # means (1 < x) and (x < 10)
```

**`and` / `or` do not return True/False  they return an operand.** This is the big one:

- `or` returns the **first truthy operand**; if all are falsy, the last one.
- `and` returns the **first falsy operand**; if all are truthy, the last one.

```python
0 or "hi"  # "hi"    0 is falsy, so or moves on and returns "hi"
"hi" or 0  # "hi"    "hi" is truthy, or stops immediately
0 and "hi"  # 0       0 is falsy, and stops immediately
5 and 10  # 10      both truthy, and returns the last
```

Practical use  a one-line default value:

```python
name = user_input or "Guest"  # falls back to "Guest" if input is empty
```

This also explains **short-circuiting**: `or` stops evaluating once it finds truthy; `and` stops once it finds falsy. That's why `x != 0 and 10/x > 1` is safe  the division never runs when x is 0.

## 3.3 Truthiness  THE trap zone

Every object in Python is either **truthy** or **falsy** when used in a condition. The complete falsy list  memorize it as one sentence: *False, None, every zero, and every empty container*:

```python
False   None   0   0.0   0j   ""   []   ()   {}   set()
```

**Everything else is truthy.** Even things that look falsy:

```python
bool(-1)  # True    nonzero is truthy, negative counts
bool("False")  # True    non-empty string, even though it spells False
bool([0])  # True    non-empty list; the 0 inside is irrelevant
bool(" ")  # True    a space is a character; the string is not empty
```

The idioms you will see in every real codebase:

```python
if my_list:  # instead of  if len(my_list) > 0:
    ...
if not my_list:  # instead of  if len(my_list) == 0:
    ...
```

**TRAP ALERT:** `if x:` is NOT the same as `if x is not None:`. If `x` is `0` or `""`, it is falsy  but it is a perfectly valid value! Rule: use `is not None` when you specifically mean "the value is missing"; use bare truthiness when "empty or zero counts as no data."

## 3.4 Control flow  the three structures

**`if` / `elif` / `else`**  checked top to bottom; first true branch wins, the rest are skipped:

```python
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"  # ← this runs; 85 failed the first check
else:
    grade = "C"
```

**`while`**  repeats while a condition holds.

**`for`**  a for-*each* loop over any iterable; there is no `for(i=0; i<n; i++)` form:

```python
for item in [10, 20, 30]:
    print(item)  # 10, then 20, then 30
```

Key differences from C/Java (interviewers ask):

- Python's `for` walks a sequence. Need numbers? `for i in range(3):` gives `0, 1, 2`.
- **No braces.** Indentation IS the syntax  a block is whatever is indented one level deeper. Mixing tabs and spaces raises `TabError`.
- **No `switch`**  until Python 3.10, which added `match` / `case` (structural pattern matching). Know it exists; for interviews, `if/elif` is still the default answer.

## 3.5 `break`, `continue`, and the trick everyone misses

- `break`  exit the loop entirely.
- `continue`  skip the rest of *this* iteration; jump to the next one.
- **`else` on a loop**  runs only if the loop finished **without `break`**:

```python
for n in [2, 4, 6, 7, 8]:
    if n % 2 == 1:
        print("odd found:", n)  # runs: 7 is odd
        break
else:
    print("all even")  # skipped, because break fired
```

Read it as: "loop ... else = loop finished cleanly." Use case: searching without a separate `found` flag.

## 3.6 `range()`  the details interviewers probe

`range(5)` → `0, 1, 2, 3, 4`  starts at 0, **stops one before the end**. `range(2, 10)` → `2..9`. `range(0, 10, 2)` → `0, 2, 4, 6, 8` (third value = step).

**SIDE NOTE:** `range` is **lazy**  it never builds a list in memory; it produces numbers one at a time on demand. That is why `range(10**9)` is instant and tiny, while `list(range(10**9))` would eat your RAM. (In Python 2, `range` DID build a list and `xrange` was the lazy one  a legacy-trivia question interviewers still enjoy.)

### The 30-Second Summary

> `/` always gives a float; `//` floors toward negative infinity; `%` gives the remainder. `and`/`or` short-circuit and return one of their *operands*, which is how `x or default` works. Every object is truthy except False, None, zero numbers, and empty containers  so `if x:` means "non-empty and non-zero," while `is None` specifically checks for missing values. `if/elif/else` runs the first true branch; `for` is a for-each; a loop's `else` runs only when no `break` happened; `range` is lazy and stops one before its end.

### The Interview Room

**Q1. "What does `print(0.1 + 0.2 == 0.3)` output?"**

- **The trick:** Most people reflexively say True.
- **What they're really testing:** Floating-point literacy  and whether you can explain, not just know.
- **Strong answer:** "False. Binary can't represent 0.1 or 0.2 exactly  each carries a tiny rounding error, so the sum is 0.30000000000000004. Every language with IEEE 754 floats does this. For money or exact decimals, use the `decimal` module."

**Q2. "What do `and` and `or` actually return?"**

- **The trick:** "True or False" is the shallow answer people give.
- **What they're really testing:** Whether you've ever used `x or default` and understood it.
- **Strong answer:** "An operand, not a boolean. `or` returns the first truthy operand, `and` returns the first falsy one  that's why `name = raw or 'Guest'` works as a default. They also short-circuit: the second operand isn't even evaluated if the first decides the result."

**Q3. "Is an empty string falsy? Is `'False'` truthy? Is `bool([0])` True or False?"**

- **The trick:** Three rapid jabs at the same weak spot.
- **Strong answer:** "Empty string falsy; `'False'` truthy  it's a non-empty string, its spelling doesn't matter; `bool([0])` is True  the list has one element, so it's non-empty. Falsy is exactly: False, None, all zeros, all empty containers."

**Q4. "When does a loop's `else` run?"**

- **What they're really testing:** Do you know a Python-specific feature most languages lack?
- **Strong answer:** "Only when the loop completes without hitting `break`  perfect for 'searched and found nothing' without a flag variable."

**Q5. "`if x:` vs `if x is not None:`  do they ever disagree?"**

- **The trick:** They look interchangeable; they are not.
- **What they're really testing:** Real-world bug awareness.
- **Strong answer:** "They disagree whenever x is falsy-but-valid: 0, 0.0, '', [], {}. `if x:` treats those as absent; `is not None` treats them as real values. If zero or empty is legitimate input, `is not None` is the correct check  otherwise the falsy check silently drops valid data."

**Q6. "What does `-7 // 2` give, and why isn't it -3?"**

- **Strong answer:** "-4. Floor division rounds toward negative infinity, not toward zero. Truncation would give -3; flooring gives -4."

---
# Lesson 4  Strings and Lists: Slicing, Copy vs Alias, Comprehensions

This is the most syntax-dense lesson  and the single most-asked topic in Python interviews. Slow down here.

## 4.1 Indexing  position numbers, and negative position numbers

A string is a sequence; every character has a position, counting from 0. There is also a second numbering system from the end:

```python
s = "PYTHON"
#  index:    0   1   2   3   4   5
#           P   Y   T   H   O   N
#  negative: -6  -5  -4  -3  -2  -1

print(s[0])  # 'P'    first
print(s[-1])  # 'N'    last, the most useful negative index
print(s[-2])  # 'O'
```

**TRAP ALERT:** indices start at **0**, not 1. In a 6-character string, `s[6]` raises `IndexError`  valid indices are 0 to 5.

## 4.2 Slicing  `s[start:stop:step]`, stop is EXCLUDED

The one rule that explains all slicing: **start is included, stop is excluded**  "up to but not including."

```python
s = "python"

print(s[1:4])  # 'yth'     positions 1,2,3 (4 excluded)
print(s[:3])  # 'pyt'     start defaults to 0
print(s[3:])  # 'hon'     stop defaults to the end
print(s[:])  # 'python'  the whole thing
print(s[::2])  # 'pto'     positions 0,2,4 (step 2)
print(s[::-1])  # 'nohtyp'  negative step walks BACKWARD = reverse!
print(s[-3:])  # 'hon'     last three characters
```

`[::-1]` is the famous one-liner for reversing a string/list  and the follow-up question is always "explain WHY it works." Your answer: *a slice with start and stop omitted covers the whole sequence; step -1 walks it backward.*

**SIDE NOTE:** Slicing also **never raises IndexError**  out-of-range slice ends are simply clamped: `"hi"[0:100]` is `"hi"`. Indexing raises; slicing forgives. A nice detail interviewers enjoy.

## 4.3 Strings are immutable  "changing" means making a new one

```python
s = "hello"
s[0] = "H"  # TypeError! 'str' object does not support item assignment
```

Every string method returns a **new** string; the original is untouched:

```python
s = "hello"
t = s.upper()
print(s)  # 'hello'   unchanged
print(t)  # 'HELLO'   a new object
```

**SIDE NOTE (formatting):** modern Python formatting is the f-string: `f"Total: {price:.2f}"` or `f"{name} is {age}"`. Know `%` formatting (`"%s" % x`) and `str.format()` exist  legacy codebases use them  but answer "f-strings" when asked the preferred way (Python 3.6+).

## 4.4 Lists  the workhorse, and its four traps

Lists are the mutable, ordered, any-type sequence. The methods you must know cold:

```python
nums = [1, 2, 3]
nums.append(4)  # [1, 2, 3, 4]         add ONE item at the end
nums.extend([5, 6])  # [1, 2, 3, 4, 5, 6]    add EACH item of an iterable
nums.insert(0, 0)  # [0, 1, 2, 3, 4, 5, 6]  insert at a position
nums.pop()  # removes and returns the LAST item
nums.pop(0)  # removes and returns item at index 0
nums.remove(3)  # removes the first occurrence of VALUE 3
nums.sort()  # sorts IN PLACE, returns None
nums.reverse()  # reverses IN PLACE
sorted(nums)  # NEW sorted list; original untouched
```

**TRAP #1  `append` vs `extend`:** `nums.append([5, 6])` appends the *list itself as one item* → `[1, 2, 3, [5, 6]]`. Extend adds the items individually.

**TRAP #2  `sort()` returns `None`:**

```python
a = [3, 1, 2]
b = a.sort()  # sorts a in place, and returns None
print(b)  # None   ← the classic bug
b = sorted(a)  # this is how you get a sorted COPY back
```

**TRAP #3  `*` repeats references, not copies:**

```python
grid = [[0] * 3] * 3  # looks like a 3x3 grid
grid[0][0] = 9
print(grid)  # [[9, 0, 0], [9, 0, 0], [9, 0, 0]]  ← ALL rows changed!
```

The outer `* 3` copied the *reference to the same inner list* three times. One row, three labels. The fix  build each row independently (a comprehension, next section):

```python
grid = [[0] * 3 for _ in range(3)]  # three genuinely separate rows
grid[0][0] = 9  # only the first row changes
```

**TRAP #4  alias vs copy**, the Lesson 2 payoff:

```python
a = [1, 2, 3]
b = a  # ALIAS  same object, two names
b.append(4)  # a is now [1, 2, 3, 4] too

c = a[:]  # COPY  a new list with the same items
# (also: c = list(a)  or  c = a.copy())
c.append(5)  # only c changes
```

**SIDE NOTE:** `a[:]` is a *shallow* copy  new outer list, but the items inside are still shared references. Deep nesting needs `copy.deepcopy` (Lesson 12).

## 4.5 List comprehensions  the most-asked syntax in Python interviews

One format to memorize:

```python
[expression for item in iterable if condition]
```

Read it as English: *"build a list: take each item, transform it with the expression, but only if the condition holds."*

```python
squares = [x * x for x in range(5)]  # [0, 1, 4, 9, 16]
evens = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]

# the loop it replaces:
squares = []
for x in range(5):
    squares.append(x * x)
```

**`if` placement changes its meaning**  this is the trick question:

```python
[x for x in nums if x > 0]  # if at the END = FILTER (keep some items)
["even" if x % 2 == 0 else "odd" for x in nums]
# if BEFORE the for = TRANSFORM each item into one of two values
```

**Why comprehensions over loops?** (1) One glance tells you it builds a list  intent is visible. (2) They're measurably faster: the interpreter uses a dedicated bytecode for the append, without repeated method lookups. Both are real interview answers.

**TRAP ALERT:** nested comprehensions read *right to left* (the inner loop comes first in reading order):

```python
flat = [x for row in matrix for x in row]  # for row... THEN for x in row
```

When a comprehension needs a third level, most senior engineers switch back to a loop. Knowing when to stop is also a skill  a fine thing to say in an interview.

### The 30-Second Summary

> Indexing is 0-based with negative indices from the end; slicing is `s[start:stop:step]` with stop excluded, and `[::-1]` reverses. Strings are immutable  methods return new strings. Lists are mutable  `append` adds one item, `extend` adds many, `sort()` works in place and returns `None` (use `sorted()` for a copy). `b = a` is an alias  mutation is shared; `b = a[:]` is a copy  mutation is not. And `[[0]*3]*3` repeats references, so all "rows" are one row. List comprehensions are `[expr for item in iterable if cond]`  trailing `if` filters, leading `if/else` transforms.

### The Interview Room

**Q1. "Reverse a string without a loop."**

- **Strong answer:** `s[::-1]`  then explain it: a full-range slice with step -1 walks the sequence backward. (Second-best answer: `"".join(reversed(s))`.)

**Q2. "What does this print?"**

```python
a = [1, 2, 3]
b = a[:]
b.append(4)
print(a, b)
```

- **The trap:** If you learned the Lesson 2 alias story but not the copy escape hatch, you might say both change.
- **Strong answer:** "`[1, 2, 3] [1, 2, 3, 4]`  `a[:]` makes a shallow copy, so b is a new list object. With `b = a` (no slice), both would print `[1, 2, 3, 4]`, because append mutates the one shared object."

**Q3. "What's wrong with `grid = [[0] * 3] * 3` followed by `grid[0][0] = 1`?"**

- **What they're really testing:** Whether you can distinguish *values* from *references* at a glance.
- **Strong answer:** "The `* 3` replicates the reference to one inner list, so all three rows are the same object  setting one cell appears to change all rows. Fix: `[[0] * 3 for _ in range(3)]`, which builds a fresh list each iteration."

**Q4. "Rewrite this loop as a comprehension  and why is the comprehension better?"**

```python
out = []
for x in nums:
    if x > 0:
        out.append(x * x)
```

- **Strong answer:** `out = [x * x for x in nums if x > 0]`. "Better" = the whole intent (transform + filter → new list) fits one readable line, and it runs on a specialized bytecode that skips repeated `append` lookups.

**Q5. "`append` vs `extend` vs `+=` on lists?"**

- **Strong answer:** "append adds one item; extend adds each element of an iterable; `+=` on a list behaves like extend. The trap: `append([5, 6])` puts the list itself inside the list as a single element."

**Q6. "Why is `x = sorted(a)` fine but `x = a.sort()` broken?"**

- **Strong answer:** "`sort()` sorts in place and returns `None`  so x becomes None and a is mutated. `sorted(a)` returns a new list and leaves a alone. In-place methods in Python traditionally return None on purpose, so you never confuse mutation with copying."

---
# Lesson 5  Tuples, Dicts, and Sets: Choosing the Right Container

## 5.1 Tuples  the immutable list, and packing/unpacking magic

A tuple is a list that can never change: `(1, 2, 3)`. Lightweight, fixed, and  because it's immutable  *hashable* (usable as a dict key, when its contents are too).

Two powers you must know:

**Packing / unpacking**  Python packs multiple values into a tuple, and unpacks them into names:

```python
point = 3, 4  # packing: point is (3, 4)
x, y = point  # unpacking: x=3, y=4

a, b = 1, 2
a, b = b, a  # THE swap  works because the right side is packed first
# (a, b) becomes (b, a), then unpacked back into a and b
```

**Returning "multiple values"**  a function returning `return x, y` really returns one tuple, which the caller unpacks:

```python
def min_max(nums):
    return min(nums), max(nums)  # one tuple


lo, hi = min_max([3, 1, 4])  # unpacked into two names
```

**TRAP ALERT:** a single-element tuple needs a comma: `(5,)`  **`(5)` is just the integer 5** with parentheses around it. `x = (5)` gives an int; `x = (5,)` gives a tuple.

**TRAP ALERT (subtle):** a tuple is *immutable at the top level*  if it contains a list, that inner list can still mutate: `t = (1, [2]); t[1].append(3)` works fine. The tuple's *structure* is frozen; its contents' contents are not.

## 5.2 Dicts  a labeled lookup, and how they really work

A dict maps **keys → values**:

```python
ages = {"alice": 30, "bob": 25}
ages["alice"]  # 30  lookup by exact key
ages["carol"] = 28  # add/update
del ages["bob"]  # delete
"alice" in ages  # True  membership checks KEYS, not values
```

The internals story (this is what senior interviewers probe):

> Internally a dict is a **hash table**. Each key is run through `hash(key)`  a function that turns the key into a number. That number decides which "bucket" the value lands in. Lookup is: hash the key → jump straight to the bucket → compare. No scanning of the whole table. That's why average dict lookup is **O(1)**  constant time whether the dict has 10 items or 10 million.

**Why keys must be hashable:** the key's hash must *never change* while it's in the dict. If keys were mutable  say you used a list and then appended to it  its hash would change, and the dict would look in the *old* bucket forever and never find it again. So Python requires keys to be immutable/hashable: strings, numbers, tuples-of-immutables. A list as a key raises `TypeError: unhashable type: 'list'`.

**The methods that separate "used Python" from "knows Python":**

```python
ages.get("dave")  # None instead of KeyError
ages.get("dave", 0)  # 0  your own default when missing

counting = {}
for word in words:
    counting[word] = counting.get(word, 0) + 1  # the counting idiom

from collections import defaultdict, Counter

d = defaultdict(int)  # missing keys auto-created with 0
c = Counter(words)  # counts everything in one line
c.most_common(3)  # top 3  free ranking
```

**SIDE NOTE (order):** since **Python 3.7, dicts preserve insertion order**  guaranteed in the language spec. Iterating a dict yields keys in the order you inserted them. Interviewers love asking this because pre-3.7 dicts had *arbitrary* order.

## 5.3 Sets  uniqueness and instant membership

```python
tags = {"python", "interview"}
tags.add("oop")  # adds only if absent  that's the point
tags.add("python")  # no error, no duplicate  silently ignored

unique = set([1, 2, 2, 3, 3])  # {1, 2, 3}  the dedupe one-liner

# math vocabulary:
a = {1, 2, 3}
b = {2, 3, 4}
a | b  # {1, 2, 3, 4}  union
a & b  # {2, 3}        intersection
a - b  # {1}            difference
```

**Why sets exist:** membership `x in my_set` is **O(1)** (hashing  same trick as dicts), while `x in my_list` is **O(n)** (scan every element). Deduplication is `set(...)` and one line.

**TRAP ALERT:** `{}` creates an empty **dict**, not an empty set! There is no literal for an empty set  you must write `set()`. Also: sets are unordered  no indexing, no slicing  because position has no meaning when items are hashed.

**SIDE NOTE:** `frozenset` is the immutable, hashable set  the only set flavor allowed as a dict key. Mentioning it unprompted is a senior move.

## 5.4 The decision table  "which container and why?"

| Need | Use | Because |
|---|---|---|
| Ordered items you'll change | `list` | mutable, indexable |
| Fixed group (coordinates, constants) | `tuple` | immutable, hashable, lighter |
| Lookups by label | `dict` | O(1) key→value |
| Uniqueness / fast membership | `set` | O(1), dedupes |
| Key→value where keys must be immutable | `tuple` keys | hashable |

### The 30-Second Summary

> Tuples are immutable lists with superpowers: packing/unpacking, `a, b = b, a`, and multi-return functions  and `(5,)` needs its comma. Dicts are hash tables: `hash(key)` picks the bucket, giving O(1) average lookup; keys must be hashable so their bucket never moves; insertion order is guaranteed since 3.7. Sets give O(1) membership and one-line dedupe with `set()`, `{}` is a dict, and frozenset is the hashable set. Choose by need: list = ordered + changeable, tuple = frozen, dict = labeled lookup, set = unique + fast membership.

### The Interview Room

**Q1. "How does a dict work internally?"**

- **The trick:** People say "key-value pairs"  that's what a dict *is*, not how it *works*.
- **What they're really testing:** Data-structure literacy behind the syntax.
- **Strong answer:** "It's a hash table. The key's hash decides its bucket; lookups jump straight there instead of scanning  O(1) average. Collisions get resolved within buckets, and when the table gets too full it rehashes into a bigger one. That's also why keys must be hashable and immutable."

**Q2. "Why can't a list be a dict key, but a tuple can?"**

- **The trick:** People answer "because lists are mutable" and stop  correct but incomplete.
- **Strong answer:** "Because the key's hash must stay stable forever. A mutable key could be changed in place after insertion  its hash changes, the dict looks in the old bucket, and the entry is lost forever. Tuples are immutable, so their hash never changes  that's the requirement, not a rule about lists specifically."

**Q3. "How would you count how often each word appears?"**

- **What they're really testing:** Idiom fluency  can you reach for the standard tools?
- **Strong answer:** "`collections.Counter(words)`  done, and `.most_common(3)` gives a ranking. Without it: `d[w] = d.get(w, 0) + 1`, or `defaultdict(int)`."

**Q4. "Are dicts ordered in Python?"**

- **The trick:** For decades the answer was "no"  people who learned old Python still say it.
- **Strong answer:** "Since 3.7, yes  insertion order, guaranteed by the language spec. Before that it was arbitrary. 3.6 preserved order too, but as an implementation detail of that CPython release."

**Q5. "What's the difference between a set and a dict?"**

- **Strong answer:** "A dict maps keys to values; a set is just the keys  uniqueness with no payload. Both hash for O(1) operations. Use a set when 'is X present?' is all you need; use a dict when each key carries data."

**Q6. "What does `x = (5)` give you?"**

- **The trap:** Parentheses around a single value are just grouping.
- **Strong answer:** "The int 5. A one-element tuple needs the trailing comma: `(5,)`. The comma is what makes the tuple, not the parentheses."

---
# Lesson 6  Functions I: Arguments, Scope, and Closures

## 6.1 The basics, stated precisely

```python
def add(a, b):  # a, b are PARAMETERS  the names in the definition
    return a + b


add(2, 3)  # 2, 3 are ARGUMENTS  the values you pass
```

A function with no `return` (or a bare `return`) returns **`None`**  it doesn't "return nothing," it returns the None object.

Python lets you call with **positional** arguments (in order) or **keyword** arguments (by name, any order):

```python
def greet(name, greeting="Hi"): ...


greet("Sam")  # positional
greet(name="Sam", greeting="Yo")  # keyword
```

## 6.2 The mutable default argument  THE trap of Python interviews

Here is the single most-asked "what's wrong with this code?" snippet in existence:

```python
def add_item(item, items=[]):  # ← the bug is HERE
    items.append(item)
    return items


print(add_item(1))  # [1]
print(add_item(2))  # [1, 2]   ← the list REMEMBERED the last call!
print(add_item(3))  # [1, 2, 3]
```

**Why:** default values are evaluated **ONCE, when `def` runs**  not on each call. That one list object is created at definition time and reused by every call that doesn't pass `items`.

The standard fix  the `None` sentinel:

```python
def add_item(item, items=None):
    if items is None:
        items = []  # a FRESH list every call
    items.append(item)
    return items
```

The one-line explanation for interviews: **"Default values are evaluated once at definition time; a mutable default is therefore shared state across calls. Fix: default to None and build inside."**

## 6.3 `*args` and `**kwargs`  collecting any number of arguments

```python
def report(name, *args, **kwargs):
    print(name)  # 'Ann'       normal argument
    print(args)  # (10, 20)    extra POSITIONALS, packed into a TUPLE
    print(kwargs)  # {'flag': True}   extra KEYWORDS, packed into a DICT


report("Ann", 10, 20, flag=True)
```

Read it as: *"collect extra positional args into args, extra keyword args into kwargs."* The stars are the mechanism; the names are convention.

The full parameter order you must be able to recite:

```python
def f(pos_only, /, standard, *args, kw_only, **kwargs): ...
```

Anything **after `*`** (or after `*args`) is **keyword-only**  callers MUST name it:

```python
def connect(host, *, timeout=5):  # timeout can't be passed positionally
    ...


connect("db.local", timeout=10)  # ok
connect("db.local", 10)  # TypeError!
```

**SIDE NOTE:** the `/` marker (Python 3.8+) works the other way: parameters *before* `/` are positional-only and can't be passed by name. Rarely used, but knowing it exists is a nice touch.

## 6.4 Scope  LEGB, the lookup order for every name

When Python sees a name, it searches four zones, in this exact order:

- **L  Local:** inside the current function
- **E  Enclosing:** inside enclosing functions (for nested defs)
- **G  Global:** the module's top level
- **B  Built-in:** `print`, `len`, `range`...

```python
x = "global"


def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)  # 'local'  L found it, stops searching

    inner()


def read_only():
    print(x)  # 'global'  no local x, E empty, G found it
```

**TRAP ALERT:** assigning to a name anywhere in a function makes Python treat it as *local for the entire function*  even before the assignment line:

```python
x = 10


def broken():
    print(x)  # UnboundLocalError! x is local (assigned below), not yet set
    x = 20
```

The escape hatches: `global x` says "the module-level x"; `nonlocal x` says "the enclosing function's x." Both are interview vocabulary, and both are widely considered a smell  prefer passing values in and returning them out.

## 6.5 Closures  functions that remember

A closure is an inner function that stays alive after the outer function returned  because it still holds references to the outer function's variables:

```python
def make_multiplier(factor):
    def multiply(x):
        return x * factor  # factor is remembered

    return multiply


double = make_multiplier(2)  # make_multiplier has RETURNED already
triple = make_multiplier(3)
print(double(5))  # 10   factor=2 still alive inside
print(triple(5))  # 15
```

`double` and `triple` are two independent closures  each captured its own `factor`. The interview sentence: **"A closure is a function plus the environment it captured  inner functions keep enclosing variables alive after the outer function returns."** (Closures are also the engine behind decorators  Lesson 7.)

**Functions are first-class objects:** they can be stored in variables, passed as arguments, returned from functions  because, per Lesson 2, they ARE objects, with type `function` and their own `id()`.

### The 30-Second Summary

> Parameters are names; arguments are values. Defaults are evaluated once at `def` time, so a mutable default is shared state across calls  the fix is a `None` sentinel. `*args` packs extra positionals into a tuple, `**kwargs` packs extra keywords into a dict, and after a `*`, parameters become keyword-only. Name lookup is LEGB: local, enclosing, global, built-in  and assigning anywhere in a function makes the name local everywhere in it (`global`/`nonlocal` are the escape hatches). A closure is an inner function plus the captured enclosing variables, which stay alive after the outer function returns  because functions are first-class objects.

### The Interview Room

**Q1. "What's wrong with `def f(x, cache=[])`  and how do you fix it?"**

- **The trick:** The code looks perfectly fine. That's the whole trap.
- **What they're really testing:** Whether you've internalized "defaults evaluated at def time."
- **Strong answer:** "The list is created once when the function is defined and shared by every call  so the 'cache' leaks between calls. Fix: `cache=None`, then `if cache is None: cache = []` inside."

**Q2. "What are `*args` and `**kwargs`?"**

- **The trap:** Vague hand-waving "for variable arguments."
- **Strong answer:** "`*args` collects extra positional arguments into a tuple; `**kwargs` collects extra keyword arguments into a dict. Order in a signature: positional, defaults, *args, keyword-only, **kwargs. The stars are also used in reverse  unpacking a list/dict at the call site: `f(*lst, **d)`."

**Q3. "What is LEGB?"**

- **What they're really testing:** Whether you can predict *which* variable a name binds to.
- **Strong answer:** "The lookup order for names: Local → Enclosing → Global → Built-in, first match wins. The trap: assignment makes a name local for the whole function  that's why `print(x)` before `x = 20` in the same function raises UnboundLocalError even when a global x exists."

**Q4. "What is a closure? Give a use."**

- **Strong answer:** "An inner function that captures enclosing variables and keeps them alive after the outer function returns  like a private, per-instance memory. `make_multiplier(2)` and `make_multiplier(3)` are independent closures with their own factor. Decorators are built on exactly this mechanism."

**Q5. "When would you use a keyword-only argument?"**

- **What they're really testing:** API design sense  do you think about call-site readability?
- **Strong answer:** "When a positional call would be unreadable: `connect(host, port, timeout=30)`  nobody can guess what a bare `30` means. Put a `*` in the signature and the compiler forces callers to name it."

**Q6. "What does a function without `return` return?"**

- **Strong answer:** "None  every function returns something; it's just None unless stated otherwise."

---
# Lesson 7  Functions II: Decorators and Lambda

## 7.1 The foundation: functions are objects

Everything about decorators falls out of one fact from Lesson 2  **functions are objects**. You can:

```python
def shout(text):
    return text.upper()


speak = shout  # assign a function to a name (no parentheses!)
print(speak("hi"))  # 'HI'


def run_with_hi(func):  # pass a function AS an argument
    return func("hi")


print(run_with_hi(shout))  # 'HI'


def make():  # return a function from a function
    return shout


print(make()("yo"))  # 'YO'
```

No `()`, no call  just the function object itself moving around. If this feels natural, decorators are trivial.

## 7.2 Decorators  built in three honest steps

A decorator is just a function that **takes a function, wraps extra behavior around it, and returns the wrapper.** Build one from scratch:

**Step 1  wrap a function in another function:**

```python
def loud_greet():
    return "hi"


def make_loud(func):
    def wrapper():
        return func() + "!!!"

    return wrapper
```

**Step 2  swap the label:** `loud_greet = make_loud(loud_greet)`  now calling `loud_greet()` returns `"hi!!!"`. The wrapper *closed over* `func` (Lesson 6: that's a closure).

**Step 3  Python gives you sugar for exactly that line:**

```python
@make_loud
def loud_greet():
    return "hi"
```

`@make_loud` means nothing more than `loud_greet = make_loud(loud_greet)`. **That's the entire secret.** The `@` is not magic; it is one assignment.

## 7.3 The real-world decorator  a timer you must be able to write

```python
import time
import functools


def timer(func):
    @functools.wraps(func)  # ← explain this (below)
    def wrapper(*args, **kwargs):  # accept anything the original accepts
        start = time.perf_counter()
        result = func(*args, **kwargs)  # call the original
        print(f"{func.__name__} took {time.perf_counter() - start:.4f}s")
        return result

    return wrapper


@timer
def slow_sum(n):
    return sum(range(n))


slow_sum(10_000_000)  # slow_sum took 0.3121s
```

Three things to narrate in an interview: the wrapper takes `*args, **kwargs` so it wraps ANY function; `func(*args, **kwargs)` passes everything through; and the result is returned so the caller still gets the value.

**Why `@functools.wraps`:** without it, the decorated function loses its identity  `slow_sum.__name__` becomes `"wrapper"`, its docstring gone. `wraps` copies the original's name, docstring, and metadata onto the wrapper. Debugging tools and help() depend on it. Saying "I always add `functools.wraps` to preserve metadata" is a strong senior signal.

## 7.4 Decorators WITH arguments  one more layer

```python
def repeat(times):  # outer: takes the ARGUMENT
    def decorator(func):  # middle: takes the FUNCTION
        def wrapper(*args, **kwargs):  # inner: does the work
            for _ in range(times):
                result = func(*args, **kwargs)
            return result

        return wrapper

    return decorator


@repeat(times=3)
def beep():
    print("beep")


beep()  # beep beep beep
```

Why three levels? `@repeat(times=3)` is a **call first**: `repeat(3)` must return the actual decorator, which then receives the function. Read it right to left: `beep = repeat(times=3)(beep)`.

## 7.5 Lambda  a one-expression, throwaway function

```python
double = lambda x: x * 2  # parameter: expression
double(5)  # 10

sorted(points, key=lambda p: p[1])  # sort pairs by second value
```

A lambda is a normal function object, restricted to a **single expression** (no statements, no assignments, no loops) and written inline. It exists for small throwaway uses  most commonly as the `key=` of a sort.

**When NOT to lambda**  the interview nuance: if a lambda gets complicated, or needs a name to be readable, `def` it. PEP 8 explicitly frowns on `name = lambda x: ...` assignments  if you're naming it, just use `def`.

**TRAP ALERT  the late-binding closure loop** (a famous gotcha):

```python
funcs = [lambda: i for i in range(3)]
print(funcs[0]())  # 2   not 0!
```

Each lambda captured the *variable* `i`, not its value at creation time. The loop ran to the end, `i` is 2, so every lambda now reads 2. Fixes: bind the current value with a default (`lambda i=i: i`) or use a generator function instead. This exact snippet is a real interview question  answer: **"closures capture variables, not values."**

### The 30-Second Summary

> Functions are objects  assignable, passable, returnable. A decorator takes a function, wraps it in a closure that adds behavior, and returns the wrapper; `@deco` is pure sugar for `f = deco(f)`. Always take `*args, **kwargs` in the wrapper and return the result; use `@functools.wraps` to keep the original's name and docstring. A decorator with arguments needs one more outer layer, because `@deco(arg)` is a *call* that must return the decorator. Lambdas are one-expression throwaways  best as `key=` in sorts; closures capture variables, not values, which is why `[lambda: i for i in range(3)]` gives you 2,2,2.

### The Interview Room

**Q1. "What is a decorator? How does it work?"**

- **The trap:** "It adds features to a function"  true, and completely hollow.
- **What they're really testing:** Can you unwrap the `@` down to an assignment?
- **Strong answer:** "A decorator is a function that takes a function, defines a wrapper closure around it, and returns the wrapper. `@timer` above `def f` is literally `f = timer(f)`. The wrapper typically takes `*args, **kwargs`, calls the original, and returns its result  with added behavior before and after."

**Q2. "Write a decorator that prints how long a function takes."**

- **What they're really testing:** Can you produce it cold, correctly, with `functools.wraps`?
- **Strong answer:** The `timer` above  narrate it: wrapper signature, pass-through call, return result, `@functools.wraps(func)` to preserve metadata.

**Q3. "What does `functools.wraps` do, and why does it matter?"**

- **Strong answer:** "It copies `__name__`, `__doc__`, and other metadata from the original function onto the wrapper. Without it, the decorated function reports itself as 'wrapper'  breaking debugging tools, logging, and `help()`. It's one line that marks you as careful."

**Q4. "How do you write a decorator that takes arguments?"**

- **Strong answer:** "Add an outer layer: the outermost function takes the argument, returns the real decorator; the decorator takes the function and returns the wrapper. `@repeat(times=3)` first calls `repeat(3)`, which yields the decorator that receives the function. Read right to left: `beep = repeat(times=3)(beep)`."

**Q5. "What's the difference between lambda and def?"**

- **Strong answer:** "A lambda is a single-expression anonymous function; `def` allows statements, docstrings, and multiple lines. Lambdas shine as inline `key=` sort functions. PEP 8 even says: if you're giving the lambda a name, just use def."

**Q6. "What does this print and why?"**

```python
fs = [lambda: i for i in range(3)]
print([f() for f in fs])
```

- **The trap:** `[0, 1, 2]` is what everyone wants to say.
- **Strong answer:** "`[2, 2, 2]`. Closures capture the *variable* `i`, not its value when the lambda was created. The loop finished with i=2, so all three functions read the final value. Fix: `lambda i=i: i`  a default argument freezes the current value."

---
# Lesson 8  OOP I: Classes, `self`, Inheritance, and Magic Methods

## 8.1 Class = blueprint, object = the actual thing

A **class** is a blueprint describing what every instance will have and do. An **object** (instance) is one real thing built from it:

```python
class Dog:
    species = "canine"  # CLASS attribute  shared by all dogs

    def __init__(self, name, age):  # runs automatically at creation
        self.name = name  # INSTANCE attributes  per dog
        self.age = age

    def bark(self):  # a METHOD  a function inside the class
        return f"{self.name} says woof"


rex = Dog("Rex", 3)  # __init__ runs; no 'rex' passed for self
print(rex.name)  # 'Rex'
print(rex.bark())  # 'Rex says woof'
print(rex.species)  # 'canine'  found on the class, shared
```

## 8.2 `self`  the question everyone gets asked first

`self` is **the instance the method was called on**. `rex.bark()` is really `Dog.bark(rex)`  Python passes `rex` in for you automatically. Inside `bark`, `self.name` means "this particular dog's name."

- `self` is **not a keyword**  it's just the conventional first parameter name. You could name it anything; you never should.
- Instance methods must take `self` as the first parameter. Forgetting it is the classic beginner bug: `def bark():` → `TypeError: bark() takes 0 positional arguments but 1 was given` (the mystery 1 IS the instance).
- You never pass `self` yourself at the call site  the dot does it.

## 8.3 `__init__`  and the trap that it's not quite the constructor

`__init__` runs automatically right after the object is created, and its job is to **initialize** the new instance (set attributes). Pedantically, `__new__` is the true constructor (it *creates* the object and returns it; `__init__` then customizes it). You will almost never write `__new__` yourself  but knowing the split is a quiet senior signal.

**TRAP ALERT:** `__init__` must return `None` (or you get `TypeError: __init__() should return None`). It configures; it does not build.

## 8.4 Class attributes vs instance attributes  the lookup rule

Python finds an attribute by checking **instance first, class second**:

```python
class Car:
    wheels = 4  # class attribute  one copy for all cars


a = Car()
b = Car()
a.wheels  # 4  found on the class
a.wheels = 3  # creates an INSTANCE attribute that shadows it
a.wheels  # 3  instance wins
b.wheels  # 4  b untouched, still reads the class
```

**TRAP ALERT  the shared mutable class attribute:**

```python
class Team:
    members = []  # shared! every team sees the SAME list


t1 = Team()
t2 = Team()
t1.members.append("ann")
print(t2.members)  # ['ann']  ← the same list leaked across instances
```

Fix: create it per instance in `__init__` (`self.members = []`). This is the OOP version of the Lesson 6 default-argument bug, and interviewers love it.

## 8.5 Inheritance  reuse a blueprint

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."


class Dog(Animal):  # Dog IS-A Animal
    def speak(self):  # override the parent's version
        return "woof"

    def fetch(self):  # add behavior the parent lacks
        return f"{self.name} fetches!"


d = Dog("Rex")
d.speak()  # 'woof'       Dog's own version
d.fetch()  # 'Rex fetches!'  Dog's addition
d.name  # 'Rex'        inherited: Animal's __init__ set it
```

`super().__init__(name)` inside a child's `__init__` calls the parent's initializer so the inherited setup still runs. Method lookup follows the same instance-first logic, but the "class" is now a chain of classes: child first, then parent, then grandparent. Attribute not found anywhere? `AttributeError`.

## 8.6 MRO and the diamond problem

What if a class inherits from **two** parents that both define the same method? Python's answer is the **MRO  Method Resolution Order**  a single, deterministic search order computed by the C3 linearization algorithm:

```python
class A:            def who(self): return "A"
class B(A):         def who(self): return "B"
class C(A):        def who(self): return "C"
class D(B, C):     pass

d = D()
d.who()                          # 'B'  B comes first in D's MRO
print([k.__name__ for k in D.__mro__])   # ['D', 'B', 'C', 'A', 'object']
```

The order is left-to-right as you list parents, then depth-first, without visiting any class twice. `D.__mro__` (or `D.mro()`) prints it. Every class ultimately inherits from `object`  everything in Python descends from it (Lesson 2: everything is an object  this is where that becomes literal).

## 8.7 Magic methods  how objects plug into Python's own syntax

Magic methods are the **dunder** (double-underscore) hooks Python calls automatically behind your syntax. Implementing them is how your objects behave like built-ins:

```python
class Money:
    def __init__(self, cents):
        self.cents = cents

    def __repr__(self):  # how it LOOKS for developers
        return f"Money({self.cents})"

    def __str__(self):  # how it LOOKS for users
        return f"${self.cents / 100:.2f}"

    def __eq__(self, other):  # enables ==
        return self.cents == other.cents

    def __add__(self, other):  # enables +
        return Money(self.cents + other.cents)


a = Money(250)
b = Money(50)
print(a)  # $2.50          __str__
print(repr(b))  # Money(50)      __repr__
print(a == b)  # False          __eq__
print(a + b)  # $3.00          __add__
```

The interview pair: **`__str__`** is for end users  readable, called by `print()`. **`__repr__`** is for developers  unambiguous, ideally "what code would rebuild this object." If `__str__` is missing, Python falls back to `__repr__`  so implementing `__repr__` alone covers both. Other dunder greatest hits: `__len__` (len), `__getitem__` (indexing/slicing), `__iter__` (for-loops  Lesson 11), `__contains__` (the `in` operator), `__lt__` (sorting uses `<`), `__call__` (makes an instance callable like a function).

### The 30-Second Summary

> A class is a blueprint; each object gets its own instance attributes set in `__init__` (an initializer  `__new__` is the real constructor), while class attributes are shared once. `self` is the instance the method was called on  `rex.bark()` is `Dog.bark(rex)`  and attribute lookup checks instance first, then class (then parent classes per the MRO, computed with C3 linearization; `D.__mro__` shows it). Shared mutable class attributes leak across instances  build per-instance state in `__init__`. Magic methods plug your objects into Python's syntax: `__str__` for print(), `__repr__` for debugging (the fallback), `__eq__`/`__add__` for operators.

### The Interview Room

**Q1. "What is `self`?"**

- **The trap:** "It refers to the class"  no. The *instance*.
- **Strong answer:** "It's the instance the method was called on  `rex.bark()` is `Dog.bark(rex)`, Python passes the instance automatically. It's convention, not a keyword  but never deviate. Forgetting `self` in a method signature is the classic error: the 'extra argument' the TypeError complains about IS the instance."

**Q2. "Is `__init__` the constructor?"**

- **The trick:** Everyone says yes.
- **Strong answer:** "Almost  `__new__` actually constructs and returns the object; `__init__` then initializes it. In practice you only ever write `__init__`, but the distinction exists, and `__init__` must return None."

**Q3. "Class attribute vs instance attribute  what's the lookup order?"**

- **What they're really testing:** Whether you can debug the shared-mutable trap.
- **Strong answer:** "Instance dict first, then the class, then the parent chain. Class attributes are shared across instances  so a mutable class attribute like `members = []` leaks appends across all instances. Per-instance state belongs in `__init__`."

**Q4. "What is MRO? What's the diamond problem?"**

- **What they're really testing:** Do you know multiple inheritance isn't chaos in Python?
- **Strong answer:** "The Method Resolution Order  the exact linear search order for attributes, computed by C3 linearization: children before parents, listed order respected, no duplicates. The diamond (D inherits B and C, both from A) is the ambiguity other languages dodge; Python resolves it deterministically  `D.__mro__` prints the chain, ending at object."

**Q5. "`__str__` vs `__repr__`?"**

- **Strong answer:** "`__str__` is the user-facing representation  print() and str() call it. `__repr__` is developer-facing  unambiguous, ideally 'the code to recreate this object' like `Money(250)`. repr() and the debugger use it, and it's the fallback when `__str__` is missing. Implement `__repr__` always; `__str__` when the display differs."

**Q6. "How does operator overloading work in Python?"**

- **Strong answer:** "Implement the dunder methods: `__add__` for `+`, `__eq__` for `==`, `__lt__` for `<` (that's what sorting uses), `__len__` for len(). The operator is pure sugar for a method call  `a + b` is `a.__add__(b)`."

---
# Lesson 9  OOP II: Property, classmethod, Abstract Classes, Dataclasses

## 9.1 "Private" attributes  Python's honest answer

Python does **not** have enforced privacy like Java's `private`. It has two conventions:

- **one underscore** `_name`  "internal, please don't touch"  a social contract, nothing stops you.
- **two underscores** `__name`  triggers **name mangling**: Python quietly renames it to `_ClassName__name` inside the class. It exists mainly to avoid name collisions in inheritance, NOT to hide anything  you can still reach it: `obj._ClassName__name`.

The cultural line interviewers like: **"Python privacy is a convention, not a wall  'we're all consenting adults.'"** Python trusts you with the internals; the underscore just marks intent.

## 9.2 `@property`  computed attributes with setter validation

The problem it solves: you exposed `obj.price` everywhere; later you need validation. In Java you'd rename to `getPrice()`/`setPrice()` and update every call site. In Python you keep the attribute interface and move the logic behind it:

```python
class Product:
    def __init__(self, price):
        self.price = price  # calls the SETTER below  even in init

    @property
    def price(self):  # the GETTER  reads like an attribute
        return self._price

    @price.setter
    def price(self, value):  # the SETTER  runs on assignment
        if value < 0:
            raise ValueError("price can't be negative")
        self._price = value


p = Product(100)
print(p.price)  # 100   no parentheses: it reads like an attribute
p.price = 150  # goes through the setter (validates)
p.price = -5  # ValueError  protected without changing the interface
```

One-liner for interviews: **"A @property turns a method into an attribute: callers read `obj.price`, not `obj.price()`  so validation can be added later without touching any call site."**

## 9.3 `classmethod` vs `staticmethod` vs instance method  the classic trio

```python
class Pizza:
    def __init__(self, ingredients):
        self.ingredients = ingredients

    def cost(self):  # INSTANCE method  self = the object
        return len(self.ingredients) * 10

    @classmethod
    def margherita(cls):  # CLASS method  cls = the class
        return cls(["tomato", "mozzarella"])  # common use: alternative constructors

    @staticmethod
    def is_valid_topping(t):  # STATIC method  no self, no cls
        return isinstance(t, str)  # a utility that belongs to the domain
```

- **Instance method**  receives `self`; works on one object's data.
- **`@classmethod`**  receives `cls` (the class itself); best for **alternative constructors**  building an object a different way (e.g., `Pizza.from_string("tomato,mushroom")`). Subclasses get the *right* class built because `cls` is polymorphic.
- **`@staticmethod`**  receives neither; a plain function parked inside the class for organization. No access to instance or class state.

Interview mnemonic: *"self = this one; cls = this kind; static = neither."*

## 9.4 Abstract classes  a contract you can't instantiate

An abstract class defines methods children MUST implement  an interface with the option of shared code:

```python
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self): ...


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):  # honoring the contract
        return self.side**2


s = Shape()  # TypeError! Can't instantiate abstract class
sq = Square(4)
sq.area()  # 16
```

Python checks at instantiation time: try to create a `Shape`  or a child that forgot `area()`  and Python refuses. That's the enforcement: not at compile time like Java, but the object is still never born.

## 9.5 Composition over inheritance

Inheritance couples a child to its parent forever ("is-a"). Composition plugs capability in as a part ("has-a"):

```python
class Engine:
    def start(self):
        return "vroom"


class Car:
    def __init__(self):
        self.engine = Engine()  # Car HAS-A Engine (composition)

    def start(self):
        return self.engine.start()  # delegate
```

Car behavior changes by swapping the engine part  no inheritance ladder needed. The accepted wisdom to recite: **"favor composition over inheritance"**  inheritance only when a true "is-a" exists (a Dog really is an Animal). Otherwise inherit for taxonomy, compose for capability.

## 9.6 Dataclasses  the boilerplate assassin (Python 3.7+)

Writing a class that just holds data used to cost you a page of `__init__`, `__repr__`, `__eq__`. The `@dataclass` decorator generates them all:

```python
from dataclasses import dataclass, field


@dataclass
class Point:
    x: int  # fields, with types (used for generation)
    y: int = 0  # default
    tags: list = field(default_factory=list)  # SAFE mutable default!


p1 = Point(1, 2)
p2 = Point(1, 2)
print(p1)  # Point(x=1, y=2)         auto __repr__
print(p1 == p2)  # True                    auto __eq__
```

**TRAP ALERT:** even in dataclasses you may NOT write `tags: list = []`  same Lesson 6 bug, Python stops you with a clear error. The fix is `field(default_factory=list)`: each instance gets a fresh list.

**SIDE NOTE (senior flag):** a **metaclass** is the class *of* a class  `type` is the metaclass of every class you define. Frameworks use metaclasses to reshape classes at creation time (Django's Model magic, ORMs, plugin registries). The interview-safe answer: "A metaclass customizes how classes themselves are created; `type` is the default. You almost never need one  the question is usually testing whether you know the object model goes one level deeper than 'classes are objects'."

### The 30-Second Summary

> Python privacy is convention: `_name` means internal, `__name` gets mangled to `_ClassName__name` (collision-avoidance, not secrecy). `@property` turns methods into attributes so validation can be added later without changing call sites. Instance methods take `self`, classmethods take `cls` (best for alternative constructors), staticmethods take neither (utilities). Abstract classes (ABC + @abstractmethod) refuse instantiation until children implement the contract. Prefer composition ("has-a") over inheritance ("is-a") unless the taxonomy is real. And `@dataclass` writes your `__init__`/`__repr__`/`__eq__` for you  with `default_factory` for safe mutable defaults.

### The Interview Room

**Q1. "Does Python support private variables?"**

- **The trick:** The binary yes/no is the trap.
- **Strong answer:** "Not enforced ones. Single underscore is convention  'internal'. Double underscore triggers name mangling to `_ClassName__name`, mainly to avoid clashes in inheritance  you can still reach it if you insist. Python's philosophy: privacy as convention, 'we're all consenting adults.'"

**Q2. "What is `@property` for?"**

- **What they're really testing:** Whether you know the Java getter/setter pattern is unnecessary in Python.
- **Strong answer:** "It exposes a method as an attribute  callers write `obj.price`, not `obj.price()`. The win: start with a plain attribute, and later add validation or computation behind the same interface with zero call-site changes. That's why you never write getters/setters up front in Python."

**Q3. "`classmethod` vs `staticmethod`  when do you use each?"**

- **What they're really testing:** The most-confused pair in Python OOP.
- **Strong answer:** "Classmethods receive `cls` and their killer use is alternative constructors  `Pizza.from_string(...)`  and they respect subclasses. Staticmethods receive nothing  a utility function that logically belongs in the class, like `is_valid_topping(t)`. If it touches instance state: instance method; class-level creation: classmethod; pure logic: staticmethod."

**Q4. "What's an abstract class? Does Python have them?"**

- **Strong answer:** "A class with methods children must implement  the `abc` module with `@abstractmethod`. Python enforces it at instantiation: an unimplemented child can't be instantiated. It's how you make a contract without inheriting behavior."

**Q5. "Why prefer composition over inheritance?"**

- **Strong answer:** "Inheritance is the tightest coupling in OOP  the child's structure is welded to the parent's, and changes ripple down. Composition plugs capability in as parts and swaps it at runtime. Inheritance only when a genuine is-a exists; otherwise compose. Deep inheritance ladders are a code smell interviewers probe for."

**Q6. "What are dataclasses?"**

- **Strong answer:** "A decorator that auto-generates `__init__`, `__repr__`, and `__eq__` for data-holding classes  you declare fields, it writes the boilerplate. Mutable defaults still need `field(default_factory=...)`  the shared-mutable-default rule applies even to generated code."

**Q7. (Senior) "What is a metaclass?"**

- **Strong answer:** "The class of a class  `type` by default. Metaclasses intercept class creation and reshape it; that's how Django's Model works. One level below classes-as-objects, and almost never needed in application code  saying *that* honestly scores better than pretending to use them daily."

---
# Lesson 10  Exceptions, Files, and Context Managers

## 10.1 Error vs exception  the precise split

- **Syntax error**  your code is malformed; caught by the parser *before anything runs* (Lesson 1).
- **Exception**  the code is grammatically fine, but something breaks *while running*: dividing by zero, opening a missing file, calling `.append` on an int. Exceptions are objects that travel upward until something catches them  and if nothing does, the program crashes with a traceback.

An exception is not a crash sentence; it's a *raised hand*. Catching it is your chance to respond.

## 10.2 The full try structure  which part runs when

```python
try:
    risky()  # the dangerous part
except ValueError as e:  # runs ONLY if that exception type occurred
    print("handled:", e)
except (KeyError, IndexError):  # several types, one handler
    print("lookup problem")
else:
    print("all clear")  # runs ONLY if NO exception occurred
finally:
    print("always")  # runs NO MATTER WHAT  even if an exception
    # was raised and even if it wasn't caught
```

The order to recite: **try → (an except that matches) → (else only on success) → finally always.** `finally` exists for cleanup that must not be skipped  closing connections, releasing locks  even when the exception continues to propagate.

**Ordering matters:** `except` blocks are checked top to bottom; put **specific types first**, catch-all last. If you list `Exception` first, it swallows everything and the specific handlers below become dead code.

## 10.3 Why bare `except:` is a crime

```python
try:
    important_work()
except:  # ← NEVER
    pass
```

Bare except catches **everything**  including `KeyboardInterrupt` (the user's Ctrl+C!) and `SystemExit`. Your program becomes unkillable and undebuggable: errors vanish silently and you spend an afternoon hunting a bug that was caught-and-discarded at line 3.

```python
except Exception as e:     # better  excludes the system-exit exceptions
    log_it(e)
    raise                   # re-raise (see below)
```

**The rule: catch the narrowest exception you can actually handle.** If you can't handle it, don't catch it  let it propagate.

## 10.4 Raising, re-raising, chaining, and custom exceptions

```python
raise ValueError("age must be positive")  # raise with a message

try:
    ...
except ValueError:
    raise  # bare raise: RE-RAISE the SAME
    # exception, traceback intact  for "log then let it continue"

raise RuntimeError("processing failed") from original_error
# chained: the new exception keeps the old one attached as __cause__
#  "while doing X, Y failed"  the traceback shows both
```

Custom exceptions  your domain's own error vocabulary:

```python
class PaymentError(Exception):  # subclass Exception (not BaseException!)
    pass


raise PaymentError("card declined")
```

One line covers the why: built-in names say *what kind* of thing broke; your own class lets callers write `except PaymentError`  precise handling instead of catching a generic `Exception` and guessing.

**SIDE NOTE:** subclass from `Exception` (application errors)  NOT `BaseException`, whose direct children include `KeyboardInterrupt` and `SystemExit`, which user code should almost never catch or raise.

## 10.5 EAFP vs LBYL  the philosophy question

Two styles of safe code, and Python has an official preference:

```python
# LBYL  Look Before You Leap
if "key" in d:  # check first...
    x = d["key"]  # ...then act

# EAFP  Easier to Ask Forgiveness than Permission
try:
    x = d["key"]  # just try it
except KeyError:  # handle the failure if it happens
    x = 0
```

Python is EAFP-first: **ask forgiveness, not permission**  try the operation and handle the exception. Reasons: the check-then-act pattern has a race condition (the world can change between check and use), it duplicates work, and in Python the try is cheap when no exception occurs. Say "EAFP" in an interview and explain the acronym  it signals you've read the culture, not just the syntax.

## 10.6 Files and `with`  the context manager

The old, dangerous way:

```python
f = open("data.txt")  # file stays OPEN if anything below raises
data = f.read()  # → leaked file handle
f.close()  # maybe never reached
```

The Pythonic way:

```python
with open("data.txt", encoding="utf-8") as f:
    data = f.read()
# f is closed HERE  guaranteed, even if read() raised an exception
```

How it works  the **context manager protocol**, two dunder methods:

- `__enter__()`  runs at the start; its return value binds to `f` (the `as` part).
- `__exit__(exc_type, exc, tb)`  runs on the way out, **always**, even during an exception. For `open`, `__exit__` closes the file. That guarantee is the whole point.

The one-line interview answer: **"`with` guarantees cleanup: `__exit__` runs no matter what  exception, return, or success  so the file closes, the lock releases, and the connection drops even on error."**

**SIDE NOTE:** you can build your own context managers  a class with `__enter__`/`__exit__`, or the delightful `@contextmanager` decorator:

```python
from contextlib import contextmanager


@contextmanager
def timer_block(label):
    start = time.perf_counter()
    try:
        yield  # everything around 'yield' is setup/teardown
    finally:
        print(label, time.perf_counter() - start)


with timer_block("batch"):
    do_work()
```

And the small utility everyone should know: `contextlib.suppress(FileNotFoundError)`  "ignore exactly this one exception," which is the *narrow*, legitimate version of silencing errors.

**File modes, one breath:** `"r"` read (default), `"w"` write  **destroys the file if it exists**, `"a"` append, `"r+"` read+write. Always pass `encoding="utf-8"` for text files  never rely on the platform default.

### The 30-Second Summary

> Syntax errors strike before running; exceptions strike during. In a try block: matching except runs on failure, else runs only on full success, finally runs always  the cleanup guarantee. Never bare-except  it swallows Ctrl+C and hides bugs; catch the narrowest thing you can handle; `raise` re-raises with traceback intact; custom exceptions subclass `Exception`. Python prefers EAFP  try and seek forgiveness  over LBYL check-first. And `with` is the context manager protocol: `__enter__` on the way in, `__exit__` guaranteed on the way out, so files, locks, and connections clean up even mid-exception.

### The Interview Room

**Q1. "What's the difference between `except`, `else`, and `finally` in a try block?"**

- **The trick:** People know except and finally; `else` surprises them.
- **Strong answer:** "except runs only when its exception type occurred; else runs only when NO exception occurred  it keeps the success path out of the risky zone, so you don't accidentally catch exceptions from your *handling* code; finally runs always  success, failure, return, even an uncaught exception passing through."

**Q2. "Why is bare `except:` considered harmful?"**

- **What they're really testing:** Production hygiene  will this person write code that hides failures?
- **Strong answer:** "It catches BaseException  including KeyboardInterrupt and SystemExit, so Ctrl+C won't even stop the program  and it silently eats real bugs. Use the narrowest exception type you can handle, log, and re-raise if you can't handle it. If you must silence something narrowly, `contextlib.suppress(ThatExactError)` exists."

**Q3. "What is EAFP?"**

- **What they're really testing:** Cultural fluency  have you absorbed Python idioms?
- **Strong answer:** "'Easier to Ask Forgiveness than Permission'  just attempt the operation and handle the exception, instead of checking conditions first (LBYL). It's the more Pythonic style: fewer race conditions, no duplicated work, and try blocks are nearly free when nothing raises. The classic example is grabbing a dict key and catching KeyError."

**Q4. "Why use `with open(...)` instead of `open(...)` + `close()`?"**

- **What they're really testing:** Do you know *guarantees*, not just style?
- **Strong answer:** "`with` invokes the context manager protocol: `__enter__` gives you the file, `__exit__` runs no matter how the block exits  success, exception, return  and closes the file. Without it, any exception between open and close leaks the handle."

**Q5. "How do you write a custom exception? Why bother?"**

- **Strong answer:** "Subclass Exception  often just `class PaymentError(Exception): pass`. The name lets callers catch exactly your domain's failure: `except PaymentError` instead of catching all Exceptions and guessing. If it's worth distinguishing, it's worth a class."

**Q6. "What does a bare `raise` inside an except block do?"**

- **Strong answer:** "Re-raises the exception currently being handled, preserving the original traceback  the 'log it but let it keep flying' pattern. Chaining variant: `raise NewError(...) from original` keeps the cause attached, so the traceback tells the whole story."

---
# Lesson 11  Iterators, Generators, Modules, and the Import System

## 11.1 Iterable vs iterator  the distinction interviewers fish for

- An **iterable** is anything that *can be walked over*  it has an `__iter__` method that hands out an iterator. Lists, strings, dicts, sets, files, `range`: all iterables.
- An **iterator** is the thing doing the walking  it has **`__next__`**, hands out the next item each time you call it, and **remembers its position**. When it's exhausted, it raises `StopIteration`.

```python
nums = [10, 20, 30]  # iterable
it = iter(nums)  # get its iterator  iter() calls __iter__
next(it)  # 10      next() calls __next__
next(it)  # 20
next(it)  # 30
next(it)  # StopIteration  the official 'finished' signal
```

**Here is what a `for` loop actually is**  the sentence that makes you sound senior:

```python
for x in nums:
    ...

# is secretly:
it = iter(nums)            # 1. get an iterator
while True:
    try:
        x = next(it)       # 2. pull the next item
    except StopIteration:   # 3. StopIteration ends the loop
        break
    ...body...
```

`for` never reads the list directly  it drives an iterator and stops at `StopIteration`. Once you see this, generators (below) stop being mysterious.

**TRAP ALERT:** iterators are one-shot travelers. And `iter()` called on an *iterator* returns the same iterator, so `for` loops over a list are fine (fresh iterator each time)  but looping over an *iterator object* twice gives you a second empty lap:

```python
gen = (x for x in range(3))
print(list(gen))  # [0, 1, 2]
print(list(gen))  # []   exhausted; nothing left to walk
```

## 11.2 Generators  functions that pause

A generator is any function containing `yield`. Calling it does **not** run the body  it returns a generator object. Each `next()` runs the body *up to the next `yield`*, hands out the value, and **freezes right there**  local variables, position, everything stays alive:

```python
def count_up():
    print("start")
    n = 0
    while True:
        yield n  # pause here, hand out n
        n += 1  # resume exactly here on the next next()


c = count_up()  # nothing printed yet  just the generator
next(c)  # 'start' prints, returns 0
next(c)  # 1  resumed after yield
```

`yield` vs `return`: `return` hands one value and kills the function. `yield` hands out a *stream* of values, pausing between them. When the generator's body ends, it raises `StopIteration`  which the `for` machinery turns into a clean loop exit.

**Why generators matter  the memory story** (the interview answer):

```python
sum([x * x for x in range(10**8)])  # builds a 100-million-item list first  GBs of RAM
sum(x * x for x in range(10**8))  # generator  produces one number at a time, tiny RAM
```

A generator produces values **lazily, on demand**  constant memory no matter the data size. That is why `range`, file-line iteration, and big pipelines are generators.

**SIDE NOTE:** generator expressions  `(expr for x in iterable)`  are lazy comprehensions: parentheses instead of brackets, one item at a time, one-shot.

## 11.3 The built-ins that ride on iterators

```python
for i, item in enumerate(["a", "b", "c"]):  # no counter variable needed
    print(i, item)  # 0 a / 1 b / 2 c

names = ["Ann", "Bob"]
ages = [30, 25]
for n, a in zip(names, ages):  # parallel walk
    print(n, a)  # Ann 30 / Bob 25

list(zip(*matrix))  # transpose trick  unzip with *
```

`enumerate` replaces the `i = 0; i += 1` counter; `zip` walks two sequences in lockstep (stops at the shorter one  a known behavior, `itertools.zip_longest` for the other way).

## 11.4 Modules and packages  the import system

- A **module** is simply a `.py` file  `math.py` is the module `math`.
- A **package** is a folder of modules (traditionally with `__init__.py`).

```python
import math  # whole module  access as math.sqrt
from math import sqrt, pi  # just the names  use them bare
import numpy as np  # alias
from mypackage import tools  # from a package
```

Every module gets a magic `__name__` attribute: `"__main__"` when the file is **run directly** (`python app.py`), or its own module name when **imported**. That's the entire meaning of the famous block:

```python
if __name__ == "__main__":
    main()  # runs when executed directly, NOT when someone imports this file
```

It's the "am I the entry point?" switch  it lets one file be both a reusable module and a runnable program.

## 11.5 pip, venv, requirements  the packaging trio

- **pip**  Python's package installer (`pip install requests`), fetching from PyPI.
- **venv** (`python -m venv .venv`)  an isolated Python environment: its own site-packages directory. Every project gets its own dependencies at its own versions  project A's `pandas 2.0` can never collide with project B's `pandas 1.5`.
- **requirements.txt**  `pip freeze > requirements.txt` records exact versions; `pip install -r requirements.txt` recreates the environment anywhere.

**Why virtual environments exist** (interview phrasing): *"Python installs packages globally by default  one shared site-packages folder. That's a version-collision disaster in waiting. A venv gives each project its own interpreter-local packages, so dependencies are per-project and reproducible."*

### The 30-Second Summary

> An iterable has `__iter__` (can be walked); an iterator has `__next__` (does the walking, remembers position, ends with StopIteration). `for` is secretly iter + next + catch StopIteration. A generator is a function with `yield`: calling it runs nothing, each next() runs to the next yield and freezes  lazy, constant-memory streams; one-shot once exhausted. enumerate pairs index+item, zip walks sequences in parallel. A module is a .py file, a package a folder; `__name__ == "__main__"` means "run directly, not imported"; venv isolates each project's packages from every other.

### The Interview Room

**Q1. "What's the difference between an iterable and an iterator?"**

- **The trap:** The words are 80% the same letters and 100% different jobs.
- **Strong answer:** "An iterable can be iterated  it implements `__iter__` and hands out an iterator. An iterator implements `__next__`, holds the position, and signals done with StopIteration. Lists are iterables; `iter(my_list)` gives you its iterator. `for` loops call iter() once, then next() until StopIteration."

**Q2. "What is a generator, and why would you use one instead of a list?"**

- **What they're really testing:** Do you understand laziness as an engineering decision?
- **Strong answer:** "A function with `yield`  calling it returns a generator object; each next() runs to the next yield and pauses, keeping state alive. The win is memory: values are produced one at a time, on demand  `sum(x*x for x in range(10**8))` runs in kilobytes where the list version needs gigabytes. Also pipelines: multiple generators compose without materializing anything in between."

**Q3. "What's the difference between `yield` and `return`?"**

- **Strong answer:** "return hands one value and terminates the function  frame destroyed. yield hands out a value and suspends  locals and position survive for the next resume. A return just becomes the StopIteration that ends iteration."

**Q4. "What happens if you iterate over a generator twice?"**

- **The trap:** Looks like a trick; it's a real bug people write.
- **Strong answer:** "Second pass is empty  generators are one-shot; they don't rewind. If you need it again, keep a list, or call the generator function a second time."

**Q5. "Why does Python have `__name__ == '__main__'`?"**

- **What they're really testing:** Can you explain the dual module/script role?
- **Strong answer:** "`__name__` is the module's name  it's `'__main__'` when the file runs directly, and the module's own name when imported. The block makes the file dual-use: a reusable module when imported, a runnable program when executed. Without it, importing the module would trigger its script behavior too."

**Q6. "What is a virtual environment and why do you need one?"**

- **Strong answer:** "System Python installs packages into one shared location  projects would fight over versions. `python -m venv .venv` creates a project-local environment with its own site-packages; each project pins its own versions, and `pip freeze` records them for exact reproduction. The 'works on my machine' defense, formalized."

---
# Lesson 12  The Grab Bag: GIL, Copies, Pickle, PEP 8, and the Classic Gotchas

This is the final theory lesson: the loose ends that decide whether you sound "interview-ready" or "actually-ready."

## 12.1 The GIL  the question every senior interviewer saves for last

**GIL = Global Interpreter Lock.** In CPython, it is a single mutex: **only one thread may execute Python bytecode at any instant**, no matter how many CPU cores you own.

The whiteboard analogy: the Python interpreter is a room with exactly **one whiteboard and one marker**. Any number of threads may enter the room, but only the one holding the marker may write. Others must wait. The marker is passed around so fast it *looks* like parallelism  but at any instant, exactly one thread is writing.

Consequences  the part that matters:

- **CPU-bound threads do NOT get faster with more threads.** Two threads doing math in pure Python share one marker  total work is the same, plus switching overhead. Often *slower* than one thread.
- **I/O-bound threads DO benefit.** While a thread waits for a network response or disk, it *puts the marker down* (releases the GIL)  others run in the meantime. This is why threading shines for downloads, DB calls, file waits.

**The decision table** (memorize this  it is the answer):

| Workload | Tool | Why |
|---|---|---|
| I/O-bound (network, disk, waiting) | `threading` or `asyncio` | threads release the GIL while waiting |
| CPU-bound (math, parsing, crunching) | `multiprocessing` | separate processes = separate interpreters = separate GILs |
| Massive concurrency of waits | `asyncio` | single-threaded, cooperative `await`  thousands of tasks |

**SIDE NOTE:** Python 3.13 shipped an experimental "free-threaded" build (no-GIL, PEP 703), and the optional build continues to mature  but the *default* CPython you'll be interviewed about still has the GIL. Mentioning the experimental build, with the caveat, is a great senior touch.

**SIDE NOTE:** NumPy sidesteps the GIL for heavy math by dropping into C and releasing the GIL during number-crunching  one more reason "Python is slow" is a shallow claim.

## 12.2 Shallow copy vs deep copy

```python
import copy

original = [[1, 2], [3, 4]]
shallow = copy.copy(original)  # new OUTER list, same inner lists
deep = copy.deepcopy(original)  # new outer AND new inner lists

shallow[0].append(99)
print(original)  # [[1, 2, 99], [3, 4]]   ← inner list is SHARED
print(deep)  # [[1, 2], [3, 4]]         wait: deep was copied BEFORE
```

Careful reading of the demo: `shallow` shares the *inner* lists with `original`, so mutating `shallow[0]` (an inner list) shows in `original`. The *outer* list of `deep` was created before that mutation, so it still holds copies of the originals.

Rules to recite: `b = a`  no copy at all, alias. `copy.copy` / `a[:]` / `a.copy()`  one new top-level object; contents still shared. `copy.deepcopy`  fully independent clone, recursively.

## 12.3 Unpacking with `*`  the Swiss army knife

```python
first, *rest = [1, 2, 3, 4]  # first=1, rest=[2, 3, 4]
first, *mid, last = [1, 2, 3, 4]  # first=1, mid=[2, 3], last=4


def f(a, b, c): ...


f(*[1, 2, 3])  # unpack a list into POSITIONAL args
f(**{"a": 1, "b": 2, "c": 3})  # unpack a dict into KEYWORD args

merged = {**defaults, **overrides}  # dict merge, right wins  one line
```

The `*` means "spread this open into individual pieces," in both directions: collecting (`*args` in Lesson 6) and expanding (here).

## 12.4 Pickle  objects in, bytes out

```python
import pickle

with open("model.pkl", "wb") as f:  # note 'b'  bytes
    pickle.dump(trained_model, f)  # serialize object to file

with open("model.pkl", "rb") as f:
    clone = pickle.load(f)  # resurrect the object
```

Pickle converts almost any Python object into a byte stream and back  for saving models, caching, sending between trusted processes.

**TRAP ALERT  the security line, always worth saying unprompted:** *never unpickle data from an untrusted source*. Loading a pickle can execute arbitrary code  a pickle file is as dangerous as an executable. JSON for sharing, pickle for your own trusted storage.

## 12.5 PEP 8  the style guide, in the eight rules interviewers expect

PEP 8 is Python's official style guide  not law, but the community's default:

1. **4 spaces per indent**  never tabs, never mixed.
2. **`snake_case`** for functions/variables/methods; **`CapWords`** for classes; **`UPPER_CASE`** for constants; **`_leading_underscore`** for internal.
3. **Imports at the top**, one per line; no `from x import *`.
4. **Spaces around operators** (`x = a + b`), no space before `(` in calls.
5. **`is` / `is not`** for None  never `== None`.
6. **Comparisons to None/True/False** the right way; don't `if x == True:`.
7. **Line length ~79**; blank lines to separate functions and classes.
8. **Docstrings** for public modules, functions, classes, and methods.

**What PEP 8 is NOT:** a straitjacket. The famous escape clause: *"consistency within a project matters more than consistency with the guide; and sometimes the guide just doesn't apply  use your judgment."* Quoting that balance scores points.

## 12.6 The classic gotchas  rapid list

Every one of these is a real interview snippet. Each traces back to a lesson in these notes:

- **Mutable default argument** (Lesson 6): `def f(x, acc=[])`  one list shared forever.
- **Shared rows** (Lesson 4): `[[0]*3]*3`  three references to one row.
- **Alias mutation** (Lesson 2): `b = a; b.append(4)`  `a` changed too.
- **Late-binding closures** (Lesson 7): `[lambda: i for i in range(3)]`  all print 2.
- **`0.1 + 0.2 != 0.3`** (Lesson 3): binary floating point.
- **Exhausted generator** (Lesson 11): iterate once, empty forever after.
- **`sort()` returns None** (Lesson 4): `x = a.sort()` is the bug.
- **Chained comparison surprise** (Lesson 3): `5 < x < 3` is `False`  no syntax error; it means `(5 < x) and (x < 3)`.
- **Small-int cache** (Lesson 2): `a is b` True for 256, not guaranteed for 257  never use `is` for numbers.

### The 30-Second Summary

> The GIL lets only one thread execute Python bytecode at a time: CPU-bound work needs multiprocessing (separate interpreters, separate locks), I/O-bound work benefits from threading (GIL released while waiting) or asyncio. Shallow copies clone the top level and share contents; deepcopy clones recursively. `*` spreads and collects; pickle serializes objects to bytes but is untrusted-input-unsafe; PEP 8 is the style guide (snake_case, CapWords, 4 spaces, imports on top, `is None`). And the classic gotchas  mutable defaults, shared rows, late-binding lambdas, exhausted generators  all trace back to one idea: know whether you're mutating the same object or making a new one.

### The Interview Room

**Q1. "What is the GIL, and how does it affect concurrency?"**

- **The trap:** "The GIL means Python has no threads"  false. Or "the GIL makes everything slow"  not for I/O.
- **What they're really testing:** Can you reason about *workload type*, not recite a slogan?
- **Strong answer:** "The Global Interpreter Lock: only one thread executes Python bytecode at any instant in CPython. So CPU-bound threading gets no speedup  often negative. But threads waiting on I/O release the GIL, so threading helps network/disk workloads. CPU-bound → multiprocessing (separate interpreters, separate GILs). High-concurrency I/O → asyncio. That workload-first decision is the real answer."

**Q2. "Shallow vs deep copy  with a nested list example."**

- **The trap:** Copying the outer list and assuming independence.
- **Strong answer:** "`copy.copy(lst)` builds a new top-level list whose elements still point at the same inner lists  mutate an inner one and both see it. `copy.deepcopy` clones recursively, fully independent. And `b = a` isn't a copy at all  just a second name."

**Q3. "What is pickling, and what's the danger?"**

- **What they're really testing:** The security awareness  the second half of the answer.
- **Strong answer:** "Pickle serializes a Python object to a byte stream and back  `pickle.dump`/`load`, used for caching and saving models. The critical caveat: unpickling untrusted data can execute arbitrary code  a pickle is as trustworthy as an executable. Use JSON for cross-system exchange; pickle only for data you produced yourself."

**Q4. "What is PEP 8? Name a few rules."**

- **What they're really testing:** Have you worked on a team codebase, or solo scripts only?
- **Strong answer:** "Python's official style guide: snake_case functions, CapWords classes, 4-space indentation, imports at the top, `is None` not `== None`, docstrings on public things. And its own built-in caveat  internal consistency beats strict compliance; judgment is part of the guide."

**Q5. "How does `a, b = b, a` work?"**

- **Strong answer:** "The right side is packed into a tuple first, then unpacked into the left-side names  no temp variable needed. All assignments on one line see the OLD values."

**Q6. "When would you use threading vs multiprocessing vs asyncio?"**

- **What they're really testing:** The decision table, reasoned from the GIL.
- **Strong answer:** "Classify the workload. Waiting (network, disk) → threads (GIL released while waiting) or asyncio (single-thread, cooperative awaits, best for thousands of connections). Computing (pure CPU) → multiprocessing, because the GIL serializes bytecode in one process. That's why the standard answer to 'make Python fast' is multiprocessing, not threads."

---
# Lesson 13  The Rapid-Fire Drill: The Night Before the Interview

Cover the right column with your hand. Say the answer out loud. Check. Any miss sends you back to that lesson  that's the link.

## Fundamentals

| Question | Answer | Lesson |
|---|---|---|
| Compiled or interpreted? | Both: source → bytecode (compiled) → PVM interprets it | 1 |
| What runs your bytecode? | The Python Virtual Machine (PVM) inside CPython | 1 |
| CPython vs Cython? | CPython = reference interpreter in C; Cython = a separate language for writing C extensions | 1 |
| Dynamically typed means? | The type lives on the object; names rebind to anything | 2 |
| Weakly typed? | No  strongly typed: `"5" + 5` raises TypeError | 2 |
| What's in an object? | Type, value, identity (id), reference count | 2 |
| `==` vs `is`? | `==` compares values; `is` compares identity (same object) | 2 |
| Memory management? | Reference counting + cycle detector | 2 |
| Pass by value or reference? | Neither  pass by object reference: mutation visible, rebinding not | 2 |
| Mutable types? | list, dict, set | 2 |
| Immutable types? | int, float, str, bool, tuple | 2 |

## Operators and control flow

| Question | Answer | Lesson |
|---|---|---|
| `7 // 2` vs `-7 // 2`? | 3 and -4  floor division rounds toward negative infinity | 3 |
| `0.1 + 0.2 == 0.3`? | False  binary floating point (IEEE 754) | 3 |
| What does `0 or "hi"` return? | "hi"  `or` returns the first truthy operand | 3 |
| What does `0 and "hi"` return? | 0  `and` returns the first falsy operand | 3 |
| Falsy list? | False, None, all zeros, empty string/list/tuple/dict/set | 3 |
| Loop `else` runs when? | The loop finished with no `break` | 3 |
| `range(5)` gives? | 0, 1, 2, 3, 4  lazy, stops before the end | 3 |
| `x++`? | SyntaxError  Python has no ++; use `x += 1` | 3 |

## Strings and lists

| Question | Answer | Lesson |
|---|---|---|
| Reverse a string? | `s[::-1]`  full-range slice, step -1 walks backward | 4 |
| `s[1:4]`? | Characters at 1, 2, 3  stop is excluded | 4 |
| Copy a list? | `a[:]`, `list(a)`, or `a.copy()`  shallow | 4 |
| `b = a` then `b.append`  does `a` change? | Yes  alias, same object | 4 |
| `append` vs `extend`? | One item vs each element of an iterable | 4 |
| `x = a.sort()` gives? | None  sort() is in-place and returns None | 4 |
| `[[0]*3]*3` then set one cell? | All rows change  the rows are the same object | 4 |
| Comprehension format? | `[expr for item in iterable if cond]`  trailing if filters, leading if/else transforms | 4 |

## Dicts, sets, tuples

| Question | Answer | Lesson |
|---|---|---|
| Dict internals? | Hash table: hash(key) → bucket → O(1) average lookup | 5 |
| List as dict key? | TypeError  unhashable; hash must stay stable | 5 |
| Dicts ordered? | Yes  insertion order, guaranteed since 3.7 | 5 |
| `x = (5)`? | Just the int 5  a one-element tuple is `(5,)` | 5 |
| `{}` creates? | An empty dict  empty set is `set()` | 5 |
| Count words? | `Counter(words)` or `d[w] = d.get(w, 0) + 1` | 5 |
| Membership is O(1) in? | sets and dicts (hashing); lists are O(n) | 5 |
| Hashable set variant? | frozenset | 5 |

## Functions

| Question | Answer | Lesson |
|---|---|---|
| `def f(x, items=[])` bug? | Default evaluated once at def time  shared across calls; fix: None sentinel | 6 |
| `*args` / `**kwargs`? | Extra positionals → tuple; extra keywords → dict | 6 |
| LEGB? | Local → Enclosing → Global → Built-in  first match wins | 6 |
| Closure? | Inner function + captured enclosing variables, alive after the outer returns | 7 |
| `@deco` means? | `f = deco(f)`  pure sugar over an assignment | 7 |
| `functools.wraps`? | Copies `__name__`/`__doc__` onto the wrapper  metadata survives | 7 |
| `[lambda: i for i in range(3)][0]()`? | 2  closures capture variables, not values | 7 |
| Keyword-only argument? | Anything after `*` in the signature  callers must name it | 6 |

## OOP

| Question | Answer | Lesson |
|---|---|---|
| `self` is? | The instance  `rex.bark()` is `Dog.bark(rex)` | 8 |
| Real constructor? | `__new__` constructs; `__init__` initializes | 8 |
| Attribute lookup? | Instance → class → parent chain (MRO) | 8 |
| MRO? | Method Resolution Order  C3 linearization; `D.__mro__` prints it | 8 |
| `__str__` vs `__repr__`? | User-readable vs developer/unambiguous; repr is the fallback | 8 |
| Private variables? | Convention only  `_name`; `__name` mangles to `_Class__name` | 9 |
| classmethod vs staticmethod? | cls (alternative constructors) vs neither (utility) | 9 |
| Abstract class? | ABC + @abstractmethod  can't instantiate until implemented | 9 |
| Dataclass? | Auto-generates `__init__`, `__repr__`, `__eq__` | 9 |

## Exceptions, files, iteration

| Question | Answer | Lesson |
|---|---|---|
| `else` on try runs when? | No exception occurred | 10 |
| `finally` runs when? | Always  even through an uncaught exception | 10 |
| Bare except? | Catches even Ctrl+C/SystemExit  never use it | 10 |
| EAFP? | Easier to Ask Forgiveness than Permission  try and handle, don't pre-check | 10 |
| `with open()` guarantees? | `__exit__` runs no matter what  file closed even on exception | 10 |
| Iterable vs iterator? | Has `__iter__` (can be walked) vs has `__next__` (walks, remembers position) | 11 |
| What is `for` internally? | `iter()` once, `next()` repeatedly, stop at StopIteration | 11 |
| Generator? | Function with `yield`  pauses at each yield, lazy, constant memory | 11 |
| Iterate a generator twice? | Second pass is empty  one-shot | 11 |
| `__name__ == "__main__"`? | True when run directly, false when imported  the dual-role switch | 11 |

## The grab bag

| Question | Answer | Lesson |
|---|---|---|
| GIL? | One lock: only one thread runs Python bytecode at a time | 12 |
| CPU-bound speedup tool? | multiprocessing  separate processes, separate GILs | 12 |
| I/O-bound tools? | threading (GIL released while waiting) or asyncio | 12 |
| Shallow vs deep copy? | New top + shared contents vs fully recursive clone | 12 |
| Pickle danger? | Unpickling untrusted data can execute code  never do it | 12 |
| `a, b = b, a`? | Right side packed into a tuple, unpacked into the names | 12 |
| PEP 8 basics? | snake_case, CapWords classes, 4 spaces, imports on top, `is None` | 12 |

---

# Final Section  How to Actually Use All This

## The night before

Run the Lesson 13 drill once, out loud, covering the answers. Every miss → reread that lesson's 30-Second Summary. That is the highest-leverage hour of study available to you.

## The morning of

Say these five paragraphs out loud, from memory if you can  they are the spine of everything above:

1. Python compiles to bytecode; the PVM interprets it. That's why we call it interpreted.
2. A variable is a name bound to an object; the type lives on the object; `==` is value, `is` is identity; mutability decides whether a "change" is in place or a new object.
3. `and`/`or` return operands and short-circuit; falsy is False, None, zero, empty  and nothing else.
4. A decorator is a function wrapping a function; `@` is one assignment of sugar; generators pause at `yield` and stream lazily.
5. The GIL serializes bytecode, so CPU work wants processes and waiting work wants threads or asyncio.

## In the room  three habits that score points

- **Think aloud.** Interviewers grade the reasoning path, not just the terminal answer. "My instinct is X, but wait  that would create an alias..." is a *better* answer than a silent correct one.
- **Narrate the trap when you see one.** "This is the mutable default argument question"  naming the pattern while solving it is the whole game.
- **When you don't know, say so  then reason anyway.** "I haven't used that, but here's how I'd figure it out" is a senior answer. Bluffing is detectable in one follow-up question, and then it's over.

## What's deliberately next (after theory)

These notes made you *theory-ready*. The natural next steps, in order:

1. **Live coding practice**  LeetCode/HackerRank easy problems using nothing but Lessons 3-5.
2. **Write the code from these notes by hand**  the timer decorator, the closure, the custom exception, the context manager. Typing them once cements them better than reading five times.
3. **Mock interviews**  a friend asks the Interview Room questions at random; you answer standing up, talking the whole time.

You now know what Python is, how it runs, how it stores, how it decides, how it structures, how it fails, and how it iterates. That is the full theory arc. Walk in like it's yours  because now it is.

*(End of notes.)*
