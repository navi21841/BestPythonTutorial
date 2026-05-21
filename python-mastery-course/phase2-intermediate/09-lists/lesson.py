# ============================================================
# TOPIC 9: LISTS DEEP DIVE
# ============================================================
# Lists are the most versatile data structure in Python.
# They are ordered, mutable, and can hold any type of data.
# ============================================================

# ------------------------------------------------------------
# 9.1 CREATING LISTS
# ------------------------------------------------------------
# Multiple ways to create lists:

# Direct:
fruits = ["apple", "banana", "cherry"]

# Empty list:
empty = []
empty = list()

# From range:
numbers = list(range(1, 11))     # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# From string:
chars = list("hello")            # ['h', 'e', 'l', 'l', 'o']

# List comprehension:
squares = [x**2 for x in range(5)]  # [0, 1, 4, 9, 16]

# Repeat:
zeros = [0] * 5                  # [0, 0, 0, 0, 0]
pattern = [1, 2] * 3             # [1, 2, 1, 2, 1, 2]

# ------------------------------------------------------------
# 9.2 INDEXING — Accessing Elements
# ------------------------------------------------------------
# Lists are 0-indexed (first item is at index 0).

fruits = ["apple", "banana", "cherry", "date", "elderberry"]

# Positive indexing (left to right):
print(fruits[0])        # apple
print(fruits[1])        # banana
print(fruits[4])        # elderberry

# Negative indexing (right to left):
print(fruits[-1])       # elderberry (last item)
print(fruits[-2])       # date (second to last)

# ------------------------------------------------------------
# 9.3 SLICING — Getting Sub-Lists
# ------------------------------------------------------------
# slice syntax: list[start:stop:step]
# start = where to begin (inclusive)
# stop = where to end (exclusive)
# step = how many to skip

fruits = ["apple", "banana", "cherry", "date", "elderberry"]

# Basic slicing:
print(fruits[1:4])      # ['banana', 'cherry', 'date'] (index 1, 2, 3)
print(fruits[:3])       # ['apple', 'banana', 'cherry'] (first 3)
print(fruits[2:])       # ['cherry', 'date', 'elderberry'] (from index 2 to end)
print(fruits[:])        # Full copy of the list

# With step:
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(numbers[::2])     # [0, 2, 4, 6, 8] (every 2nd item)
print(numbers[1::2])    # [1, 3, 5, 7, 9] (every 2nd starting from 1)

# Reverse:
print(numbers[::-1])    # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
print(fruits[::-1])     # Reversed list

# Negative step:
print(numbers[8:2:-1])  # [8, 7, 6, 5, 4, 3] (reverse from 8 to 3)

# ------------------------------------------------------------
# 9.4 LIST METHODS
# ------------------------------------------------------------

# Adding elements:
fruits = ["apple", "banana"]

fruits.append("cherry")           # Add to end
print(fruits)                     # ['apple', 'banana', 'cherry']

fruits.insert(1, "blueberry")     # Insert at index 1
print(fruits)                     # ['apple', 'blueberry', 'banana', 'cherry']

fruits.extend(["date", "fig"])    # Add multiple items
print(fruits)                     # ['apple', 'blueberry', 'banana', 'cherry', 'date', 'fig']

# Difference between append and extend:
a = [1, 2]
a.append([3, 4])     # Adds the LIST as one item
print(a)              # [1, 2, [3, 4]]

b = [1, 2]
b.extend([3, 4])     # Adds each ITEM individually
print(b)              # [1, 2, 3, 4]

# Removing elements:
fruits = ["apple", "banana", "cherry", "banana", "date"]

fruits.remove("banana")    # Removes FIRST occurrence of "banana"
print(fruits)              # ['apple', 'cherry', 'banana', 'date']

popped = fruits.pop()      # Removes and returns LAST item
print(popped)              # date
print(fruits)              # ['apple', 'cherry', 'banana']

popped = fruits.pop(0)     # Removes and returns item at index 0
print(popped)              # apple
print(fruits)              # ['cherry', 'banana']

fruits.clear()             # Removes ALL items
print(fruits)              # []

# Finding elements:
numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5]

print(numbers.index(5))     # 4 (index of first 5)
print(numbers.count(1))     # 2 (two 1s in the list)
print(5 in numbers)         # True
print(7 in numbers)         # False

# Sorting:
numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5]

numbers.sort()              # Sort in place (modifies original)
print(numbers)              # [1, 1, 2, 3, 4, 5, 5, 6, 9]

numbers.sort(reverse=True)  # Sort descending
print(numbers)              # [9, 6, 5, 5, 4, 3, 2, 1, 1]

# sorted() returns a NEW sorted list (doesn't modify original):
original = [3, 1, 4, 1, 5]
new_sorted = sorted(original)
print(original)             # [3, 1, 4, 1, 5] (unchanged)
print(new_sorted)           # [1, 1, 3, 4, 5]

# Sorting with a key:
words = ["banana", "apple", "cherry", "date"]
words.sort(key=len)         # Sort by length
print(words)                # ['date', 'apple', 'banana', 'cherry']

words.sort(key=str.lower)   # Case-insensitive sort
print(words)

# Reversing:
fruits = ["apple", "banana", "cherry"]
fruits.reverse()            # Reverse in place
print(fruits)               # ['cherry', 'banana', 'apple']

# ------------------------------------------------------------
# 9.5 LIST COMPREHENSIONS — Deep Dive
# ------------------------------------------------------------
# [expression for item in iterable if condition]

# Basic:
squares = [x**2 for x in range(10)]
print(squares)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# With filter:
evens = [x for x in range(20) if x % 2 == 0]
print(evens)    # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# With transformation:
names = ["alice", "BOB", "Charlie"]
proper = [name.title() for name in names]
print(proper)   # ['Alice', 'Bob', 'Charlie']

# Nested conditionals:
numbers = range(10)
labels = ["even" if x % 2 == 0 else "odd" for x in numbers]
print(labels)

# Flattening a matrix:
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [num for row in matrix for num in row]
print(flat)     # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Nested comprehension (creating matrix):
matrix = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(matrix)   # [[1, 2, 3], [2, 4, 6], [3, 6, 9]]

# With function calls:
words = ["hello", "world", "python"]
lengths = [(word, len(word)) for word in words]
print(lengths)  # [('hello', 5), ('world', 5), ('python', 6)]

# ------------------------------------------------------------
# 9.6 COMMON LIST PATTERNS
# ------------------------------------------------------------

# Pattern 1: Removing duplicates while preserving order
def dedupe(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

print(dedupe([1, 2, 2, 3, 3, 3, 1, 4]))  # [1, 2, 3, 4]

# Pattern 2: Chunking a list
def chunk(lst, size):
    return [lst[i:i + size] for i in range(0, len(lst), size)]

print(chunk([1, 2, 3, 4, 5, 6, 7, 8, 9], 3))
# [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# Pattern 3: Interleaving two lists
def interleave(a, b):
    return [item for pair in zip(a, b) for item in pair]

print(interleave([1, 3, 5], [2, 4, 6]))  # [1, 2, 3, 4, 5, 6]

# Pattern 4: Rotating a list
def rotate(lst, n):
    n = n % len(lst)
    return lst[-n:] + lst[:-n]

print(rotate([1, 2, 3, 4, 5], 2))  # [4, 5, 1, 2, 3]

# Pattern 5: Finding duplicates
def find_dupes(lst):
    seen = set()
    dupes = set()
    for item in lst:
        if item in seen:
            dupes.add(item)
        seen.add(item)
    return list(dupes)

print(find_dupes([1, 2, 3, 2, 4, 3, 5]))  # [2, 3]

# ============================================================
# COMMON MISTAKES
# ============================================================

# MISTAKE 1: Modifying list while iterating
# WRONG:
# for item in my_list:
#     if item == "bad":
#         my_list.remove(item)  # Skips items!
# RIGHT:
# my_list = [item for item in my_list if item != "bad"]

# MISTAKE 2: Shallow copy vs deep copy
# a = [[1, 2], [3, 4]]
# b = a[:]           # Shallow copy — inner lists are shared!
# b[0][0] = 99
# print(a)           # [[99, 2], [3, 4]] — a is modified too!
# Fix: import copy; b = copy.deepcopy(a)

# MISTAKE 3: Using list as default argument
# def func(items=[]):  # Shared between calls!
# Fix: def func(items=None): if items is None: items = []

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: List manipulation
# Given: numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
# 1. Remove all duplicates
# 2. Sort in descending order
# 3. Get the top 3 values
# 4. Calculate the sum and average

# YOUR CODE HERE:


# EXERCISE 2: Matrix operations
# Create functions for:
# - transpose(matrix) — swap rows and columns
# - multiply_row(row, scalar) — multiply row by number
# - add_rows(row1, row2) — add two rows together

# YOUR CODE HERE:


# EXERCISE 3: List algorithms
# Implement:
# - binary_search(sorted_list, target)
# - merge_sorted(list1, list2)
# - flatten(nested_list)

# YOUR CODE HERE:


# ============================================================
# MINI PROJECT: Student Grade Analyzer
# ============================================================
# Build a program that:
# 1. Stores multiple students with their test scores
# 2. Calculates each student's average
# 3. Finds the class average, highest, and lowest
# 4. Ranks students by average
# 5. Generates a formatted report

# YOUR CODE HERE:


# SOLUTION:
students = [
    {"name": "Alice", "scores": [85, 92, 78, 90]},
    {"name": "Bob", "scores": [72, 68, 75, 80]},
    {"name": "Charlie", "scores": [95, 88, 92, 97]},
    {"name": "Diana", "scores": [60, 65, 70, 55]},
    {"name": "Eve", "scores": [88, 82, 90, 85]},
]

# Calculate averages
for student in students:
    student["average"] = sum(student["scores"]) / len(student["scores"])

# Rank by average
ranked = sorted(students, key=lambda s: s["average"], reverse=True)

# Class statistics
all_scores = [s for student in students for s in student["scores"]]
class_avg = sum(all_scores) / len(all_scores)
highest = ranked[0]
lowest = ranked[-1]

# Report
print("=" * 60)
print("STUDENT GRADE REPORT")
print("=" * 60)
print(f"{'Rank':<6} {'Name':<12} {'Average':<10} {'Grade':<6}")
print("-" * 60)

for i, student in enumerate(ranked, 1):
    avg = student["average"]
    grade = "A" if avg >= 90 else "B" if avg >= 80 else "C" if avg >= 70 else "D" if avg >= 60 else "F"
    print(f"{i:<6} {student['name']:<12} {avg:<10.1f} {grade:<6}")

print("-" * 60)
print(f"Class Average: {class_avg:.1f}")
print(f"Highest: {highest['name']} ({highest['average']:.1f})")
print(f"Lowest:  {lowest['name']} ({lowest['average']:.1f})")
print("=" * 60)
