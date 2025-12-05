# Lists

L = [3, 1, 3, 1, 5, 9, 2]
print("Initial list:", L)
L_no_dup = sorted(list(set(L)))
print("First 3 elements:", L_no_dup[:3])

# Re-creation

tuple_L = tuple(L_no_dup)
set_L = set(L_no_dup)
dict_L = {i: x for i, x in enumerate(L_no_dup)}
print("Tuple:", tuple_L)
print("Set:", set_L)
print("Dictionary:", dict_L)

# Tuple

t = (1, 2, 3)
print("Tuple:", t)

try:
    t[0] = 9
except TypeError:
    print("Error: tuples are immutable")
print("Conversion:", list(t), "→", tuple(list(t)))

# Sets

A = {1, 2, 3}
B = {3, 4, 5}
print("Union:", A | B)
print("Intersection:", A & B)
print("Difference:", A - B)
print("A ⊂ B ?", A < B)
print("Conversion to list:", list(A))

# Dictionaries

d = {'a': 3, 'b': 5, 'c': 3}
d['d'] = 4
d.pop('a')
d.update({'b': 7})
print("Dictionary:", d)
print("Keys:", list(d.keys()))
print("Values:", list(d.values()))

# Task 3-4

import re

# Text processing
text = "Repeat repeat repeat; test TEST."
words = re.findall(r"\w+", text.lower())
unique = set(words)
tuple_sorted = tuple(sorted(words, key=len))
freq = {w: words.count(w) for w in unique}

print("\n TEXT ANALYSIS ")
print("Word list:", words)
print("Unique words:", unique)
print("Sorted tuple:", tuple_sorted)
print("Frequency dictionary:", freq)
print("Total words:", len(words), "Unique:", len(unique))

# Number list processing
nums = [2, 3, 5, 7, 11, 13, 11, 7]
seen, unique_nums = set(), []

for x in nums:
    if x not in seen:
        seen.add(x)
        unique_nums.append(x)

even = {x for x in unique_nums if x % 2 == 0}
tuple_min = tuple(sorted(unique_nums)[:5])
d_nums = {i: v for i, v in enumerate(unique_nums)}

print("\n NUMBER LIST ANALYSIS ")
print("Without duplicates:", unique_nums)
print("Even numbers:", even)
print("Tuple of minimal values:", tuple_min)
print("Index → value dictionary:", d_nums)
print("Min:", min(unique_nums), "Max:", max(unique_nums))

# Task 5

names = ["Dan", "Oleg", "Iva", "Max"]
scores = [92, 67, 81, 75]

students = dict(zip(names, scores))
passed = [name for name, mark in students.items() if mark >= 75]

print("\n TASK 5 ")
print("Students dictionary:", students)
print("Number of students with score ≥ 75:", len(passed))
