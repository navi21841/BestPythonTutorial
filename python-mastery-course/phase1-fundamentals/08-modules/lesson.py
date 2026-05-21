# ============================================================
# TOPIC 8: MODULES AND IMPORTS
# ============================================================
# Modules are files containing Python code (functions, classes, variables).
# They let you organize code into separate files and reuse code
# written by others. Python has a massive standard library.
# ============================================================

# ------------------------------------------------------------
# 8.1 IMPORTING MODULES
# ------------------------------------------------------------

# Import entire module:
import math

print(math.pi)              # 3.141592653589793
print(math.sqrt(16))        # 4.0
print(math.ceil(4.3))       # 5
print(math.floor(4.7))      # 4

# Import specific items:
from math import pi, sqrt

print(pi)                   # Can use directly, no "math." prefix
print(sqrt(25))             # 5.0

# Import with alias:
import datetime as dt

now = dt.datetime.now()
print(now)

# Import everything (avoid this — pollutes namespace):
# from math import *
# print(sqrt(16))    # Works but you don't know where sqrt came from

# ------------------------------------------------------------
# 8.2 USEFUL STANDARD LIBRARY MODULES
# ------------------------------------------------------------

# random — Random numbers and selections
import random

print(random.random())              # Random float 0.0 to 1.0
print(random.randint(1, 10))        # Random int 1 to 10 (inclusive)
print(random.choice(["a", "b", "c"]))  # Random item from list
print(random.sample(range(100), 5)) # 5 unique random numbers
random.shuffle([1, 2, 3, 4, 5])    # Shuffle a list in place

# datetime — Date and time
from datetime import datetime, timedelta

now = datetime.now()
print(now)                          # 2024-01-15 14:30:45.123456
print(now.year, now.month, now.day)
print(now.strftime("%Y-%m-%d"))     # "2024-01-15"
print(now.strftime("%H:%M:%S"))     # "14:30:45"

tomorrow = now + timedelta(days=1)
print(tomorrow.strftime("%Y-%m-%d"))

# os — Operating system interaction
import os

print(os.getcwd())                  # Current directory
print(os.listdir("."))              # Files in current directory
print(os.environ.get("PATH"))       # Environment variable

# sys — System-specific info
import sys

print(sys.version)                  # Python version
print(sys.platform)                 # Operating system
print(sys.path)                     # Module search paths

# json — JSON handling
import json

data = {"name": "Alice", "age": 25}
json_string = json.dumps(data)      # Dict to JSON string
print(json_string)

parsed = json.loads(json_string)    # JSON string to dict
print(parsed)

# collections — Specialized containers
from collections import Counter, defaultdict, namedtuple

# Counter — Count occurrences:
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
counts = Counter(words)
print(counts)                       # Counter({'apple': 3, 'banana': 2, 'cherry': 1})
print(counts.most_common(2))        # [('apple', 3), ('banana', 2)]

# defaultdict — Dict with default values:
word_groups = defaultdict(list)
for word in ["apple", "banana", "avocado", "blueberry", "cherry"]:
    word_groups[word[0]].append(word)
print(dict(word_groups))            # {'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}

# namedtuple — Named tuple (like a lightweight class):
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(p.x, p.y)                    # 3 4

# pathlib — Modern file paths (covered in detail later)
from pathlib import Path

# itertools — Iterator utilities
import itertools

# Chain iterables:
combined = list(itertools.chain([1, 2], [3, 4], [5, 6]))
print(combined)                     # [1, 2, 3, 4, 5, 6]

# Permutations and combinations:
print(list(itertools.permutations("ABC", 2)))
print(list(itertools.combinations("ABC", 2)))

# functools — Function utilities
from functools import reduce, lru_cache

# Reduce — Apply function cumulatively:
numbers = [1, 2, 3, 4, 5]
product = reduce(lambda a, b: a * b, numbers)
print(product)                      # 120 (1*2*3*4*5)

# ------------------------------------------------------------
# 8.3 CREATING YOUR OWN MODULES
# ------------------------------------------------------------
# Any .py file is a module! The filename becomes the module name.

# Step 1: Create a file called "my_utils.py":
# my_utils.py:
# def greet(name):
#     return f"Hello, {name}!"
#
# def add(a, b):
#     return a + b
#
# PI = 3.14159

# Step 2: Import and use it:
# import my_utils
# print(my_utils.greet("Alice"))
# print(my_utils.PI)

# Or import specific items:
# from my_utils import greet, PI
# print(greet("Bob"))

# ------------------------------------------------------------
# 8.4 PACKAGES — Organizing Modules in Folders
# ------------------------------------------------------------
# A package is a folder with an __init__.py file.
#
# my_package/
# ├── __init__.py       (makes it a package)
# ├── math_tools.py
# ├── string_tools.py
# └── utils/
#     ├── __init__.py
#     └── helpers.py
#
# Usage:
# from my_package.math_tools import calculate
# from my_package.string_tools import clean_text
# from my_package.utils.helpers import format_output

# __init__.py can be empty or can control what gets exported:
# __init__.py:
# from .math_tools import calculate
# from .string_tools import clean_text
#
# This lets users do:
# from my_package import calculate, clean_text

# ------------------------------------------------------------
# 8.5 __name__ == "__main__"
# ------------------------------------------------------------
# This pattern lets a file work both as a module AND a script.
# When you import a file, __name__ is the module name.
# When you run a file directly, __name__ is "__main__".

# my_module.py:
# def greet(name):
#     return f"Hello, {name}!"
#
# if __name__ == "__main__":
#     # This code only runs when the file is executed directly
#     # It does NOT run when the file is imported
#     print(greet("World"))
#     print("This is a standalone script")

# WHY? Because when you import a file, you usually don't want
# its test/demo code to run automatically.

# ------------------------------------------------------------
# 8.6 pip — Installing Third-Party Packages
# ------------------------------------------------------------
# pip is Python's package manager. It installs packages from PyPI.
#
# Terminal commands:
#   pip install requests           Install a package
#   pip install requests==2.28.0   Install specific version
#   pip install --upgrade requests Upgrade to latest version
#   pip uninstall requests         Remove a package
#   pip list                       List installed packages
#   pip freeze > requirements.txt  Save current packages
#   pip install -r requirements.txt Install from file
#
# ALWAYS use virtual environments (covered in Topic 14)!

# Example: After pip install requests
# import requests
# response = requests.get("https://api.github.com")
# print(response.status_code)

# ------------------------------------------------------------
# 8.7 MODULE SEARCH PATH
# ------------------------------------------------------------
# When you do "import something", Python looks in this order:
# 1. Current directory
# 2. PYTHONPATH environment variable
# 3. Standard library directories
# 4. Site-packages (where pip installs things)

import sys
print("Module search path:")
for path in sys.path:
    print(f"  {path}")

# You can add to the path:
# sys.path.append("/my/custom/modules")

# ============================================================
# COMMON MISTAKES
# ============================================================

# MISTAKE 1: Circular imports
# a.py imports b.py, and b.py imports a.py → Error!
# Fix: Restructure code to avoid circular dependencies

# MISTAKE 2: Naming your file the same as a standard module
# Don't name your file "random.py" or "math.py" — it shadows
# the real module and causes confusing errors.

# MISTAKE 3: Importing everything with *
# from math import *    # Pollutes namespace, hides where things come from
# Fix: Import specific items or use the module name

# MISTAKE 4: Not using virtual environments
# Installing packages globally can cause version conflicts
# Fix: Always use venv (covered in Topic 14)

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: Random password generator
# Use the random module to generate a random password
# with a given length, including uppercase, lowercase,
# digits, and special characters.

# YOUR CODE HERE:


# EXERCISE 2: Date calculator
# Use datetime to:
# - Calculate days between two dates
# - Find what day of the week a date falls on
# - Calculate age from birthdate

# YOUR CODE HERE:


# EXERCISE 3: Create a module
# Create a file called "string_utils.py" with functions:
# - reverse_string(s)
# - count_words(s)
# - is_palindrome(s)
# - capitalize_words(s)
# Then import and use it from another file.

# YOUR CODE HERE:


# ============================================================
# MINI PROJECT: Module-Based Task Manager
# ============================================================
# Create a task manager with these modules:
# 1. task_manager.py — Core logic (add, remove, list, complete)
# 2. storage.py — Save/load tasks to/from JSON file
# 3. display.py — Format and display tasks
# 4. main.py — Main program with menu

# YOUR CODE HERE:

# Here's the structure:
# task_manager_project/
# ├── main.py
# ├── task_manager.py
# ├── storage.py
# └── display.py

# storage.py content:
import json
from datetime import datetime

def save_tasks(tasks, filename="tasks.json"):
    with open(filename, "w") as f:
        json.dump(tasks, f, indent=2, default=str)

def load_tasks(filename="tasks.json"):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

# task_manager.py content:
def add_task(tasks, title, priority="medium"):
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "priority": priority,
        "completed": False,
        "created_at": datetime.now().isoformat()
    }
    tasks.append(task)
    return task

def complete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return True
    return False

def remove_task(tasks, task_id):
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks.pop(i)
            return True
    return False

def get_tasks(tasks, show_completed=True):
    if show_completed:
        return tasks
    return [t for t in tasks if not t["completed"]]

# display.py content:
def display_tasks(tasks):
    if not tasks:
        print("No tasks!")
        return

    print("\n" + "=" * 50)
    print(f"{'ID':<5} {'Status':<10} {'Priority':<10} {'Title'}")
    print("-" * 50)
    for task in tasks:
        status = "✓" if task["completed"] else "○"
        print(f"{task['id']:<5} {status:<10} {task['priority']:<10} {task['title']}")
    print("=" * 50)

# main.py:
def main():
    tasks = load_tasks()

    while True:
        print("\n1. Add | 2. Complete | 3. Remove | 4. List | 5. Exit")
        choice = input("Choice: ")

        if choice == "1":
            title = input("Task title: ")
            priority = input("Priority (low/medium/high): ") or "medium"
            add_task(tasks, title, priority)
            save_tasks(tasks)
            print("Task added!")
        elif choice == "2":
            task_id = int(input("Task ID to complete: "))
            if complete_task(tasks, task_id):
                save_tasks(tasks)
                print("Task completed!")
            else:
                print("Task not found")
        elif choice == "3":
            task_id = int(input("Task ID to remove: "))
            if remove_task(tasks, task_id):
                save_tasks(tasks)
                print("Task removed!")
            else:
                print("Task not found")
        elif choice == "4":
            display_tasks(tasks)
        elif choice == "5":
            break

# Uncomment to run:
# if __name__ == "__main__":
#     main()
