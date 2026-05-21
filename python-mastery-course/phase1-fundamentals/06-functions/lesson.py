# ============================================================
# TOPIC 6: FUNCTIONS
# ============================================================
# Functions are reusable blocks of code that perform a task.
# Think of them as machines: you put something in, it does
# something, and gives you something back.
#
# WHY use functions?
# - Avoid repeating code (DRY: Don't Repeat Yourself)
# - Organize code into logical pieces
# - Make code easier to test and debug
# - Make code reusable across projects
# ============================================================

# ------------------------------------------------------------
# 6.1 DEFINING AND CALLING FUNCTIONS
# ------------------------------------------------------------
# def keyword defines a function.
# Calling = using the function by adding ()

def greet():
    print("Hello, World!")

greet()     # Output: Hello, World!
greet()     # Output: Hello, World! (can call as many times as you want)

# ------------------------------------------------------------
# 6.2 PARAMETERS — Inputs to Functions
# ------------------------------------------------------------
# Parameters are variables listed in the function definition.
# Arguments are the actual values you pass when calling.

def greet(name):             # "name" is a parameter
    print(f"Hello, {name}!")

greet("Alice")               # "Alice" is an argument
greet("Bob")                 # "Bob" is an argument

# Multiple parameters:
def introduce(name, age, city):
    print(f"I'm {name}, {age} years old, from {city}.")

introduce("Alice", 25, "New York")

# ------------------------------------------------------------
# 6.3 RETURN VALUES — Getting Output from Functions
# ------------------------------------------------------------
# return sends a value back to the caller.
# Without return, a function returns None by default.

def add(a, b):
    return a + b

result = add(3, 5)
print(result)        # Output: 8

# Without return:
def say_hello(name):
    print(f"Hello, {name}")
    # No return statement

result = say_hello("Alice")
print(result)        # Output: None

# Returning multiple values (actually returns a tuple):
def get_stats(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

minimum, maximum, average = get_stats([1, 2, 3, 4, 5])
print(f"Min: {minimum}, Max: {maximum}, Avg: {average}")
# Output: Min: 1, Max: 5, Avg: 3.0

# Early return (useful for validation):
def divide(a, b):
    if b == 0:
        return None           # Early exit
    return a / b

print(divide(10, 3))   # Output: 3.333...
print(divide(10, 0))   # Output: None

# ------------------------------------------------------------
# 6.4 DEFAULT ARGUMENTS
# ------------------------------------------------------------
# You can give parameters default values.
# If the caller doesn't provide them, the default is used.

def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet("Alice")              # Output: Hello, Alice!
greet("Alice", "Hi")       # Output: Hi, Alice!
greet("Alice", "Hey")      # Output: Hey, Alice!

# Multiple defaults:
def create_user(name, role="viewer", active=True):
    return {"name": name, "role": role, "active": active}

print(create_user("Alice"))
print(create_user("Bob", "admin"))
print(create_user("Charlie", "editor", False))

# IMPORTANT: Default arguments are evaluated ONCE at definition time.
# This matters with mutable defaults (lists, dicts):
def bad_append(item, lst=[]):    # DON'T do this!
    lst.append(item)
    return lst

print(bad_append(1))    # [1]
print(bad_append(2))    # [1, 2] — The list persists! Bug!

# RIGHT way:
def good_append(item, lst=None):
    if lst is None:
        lst = []
    lst.append(item)
    return lst

print(good_append(1))    # [1]
print(good_append(2))    # [2] — Fresh list each time

# ------------------------------------------------------------
# 6.5 KEYWORD ARGUMENTS
# ------------------------------------------------------------
# You can pass arguments by name (keyword) instead of position.

def create_profile(name, age, city):
    return f"{name}, {age}, from {city}"

# Positional (order matters):
print(create_profile("Alice", 25, "NYC"))

# Keyword (order doesn't matter):
print(create_profile(city="NYC", name="Alice", age=25))

# Mix positional and keyword (positional must come first):
print(create_profile("Alice", age=25, city="NYC"))

# WHY use keyword arguments?
# - Makes code more readable
# - Useful for functions with many parameters
# - Required when you have default arguments but want to skip some

# ------------------------------------------------------------
# 6.6 *args AND **kwargs — Variable Arguments
# ------------------------------------------------------------
# *args: Accept any number of positional arguments (as a tuple)
# **kwargs: Accept any number of keyword arguments (as a dict)

def sum_all(*args):
    print(f"Arguments: {args}")    # args is a tuple
    return sum(args)

print(sum_all(1, 2, 3))           # 6
print(sum_all(1, 2, 3, 4, 5))     # 15

def print_info(**kwargs):
    print(f"Keyword args: {kwargs}")  # kwargs is a dict
    for key, value in kwargs.items():
        print(f"  {key}: {value}")

print_info(name="Alice", age=25, city="NYC")

# Combining all parameter types:
def example(a, b, *args, default="hello", **kwargs):
    print(f"a={a}, b={b}")
    print(f"args={args}")
    print(f"default={default}")
    print(f"kwargs={kwargs}")

example(1, 2, 3, 4, default="world", x=10, y=20)

# ------------------------------------------------------------
# 6.7 LAMBDA FUNCTIONS — Anonymous Functions
# ------------------------------------------------------------
# Lambda = one-line, nameless function.
# Syntax: lambda parameters: expression

# Regular function:
def square(x):
    return x ** 2

# Lambda equivalent:
square_lambda = lambda x: x ** 2

print(square(5))          # 25
print(square_lambda(5))   # 25

# Lambda with multiple arguments:
add = lambda a, b: a + b
print(add(3, 5))          # 8

# Lambdas are most useful as arguments to other functions:
numbers = [1, 5, 3, 9, 2, 8, 4, 7, 6]

# Sort by custom key:
sorted_nums = sorted(numbers, key=lambda x: -x)  # Descending
print(sorted_nums)  # [9, 8, 7, 6, 5, 4, 3, 2, 1]

# Sort list of dicts by a key:
people = [
    {"name": "Charlie", "age": 35},
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 30},
]
sorted_people = sorted(people, key=lambda p: p["age"])
print(sorted_people)

# Filter with lambda:
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4, 6, 8, 10]

# Map with lambda:
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)  # [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]

# ------------------------------------------------------------
# 6.8 SCOPE — Where Variables Live
# ------------------------------------------------------------
# Scope determines where a variable can be accessed.
# LEGB Rule: Local → Enclosing → Global → Built-in

# LOCAL SCOPE — Variables inside a function:
def my_function():
    x = 10           # Local to my_function
    print(x)

my_function()        # Output: 10
# print(x)           # ERROR! x doesn't exist here

# GLOBAL SCOPE — Variables outside all functions:
y = 20               # Global

def other_function():
    print(y)         # Can READ global variables

other_function()     # Output: 20

# MODIFYING global variables (use global keyword):
count = 0

def increment():
    global count     # Declares we're using the global variable
    count += 1

increment()
increment()
print(count)         # Output: 2

# WARNING: Avoid global variables when possible. They make code hard to track.

# ENCLOSING SCOPE — Variables in outer function:
def outer():
    x = "outer"
    def inner():
        print(x)     # Can access enclosing scope
    inner()

outer()              # Output: outer

# CLOSURES — Functions that remember their enclosing scope:
def make_multiplier(n):
    def multiplier(x):
        return x * n      # n is remembered from the enclosing scope
    return multiplier

double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))     # 10
print(triple(5))     # 15

# ------------------------------------------------------------
# 6.9 DOCSTRINGS — Documenting Functions
# ------------------------------------------------------------
# A docstring is a string that describes what a function does.
# It goes right after the def line.

def calculate_bmi(weight, height):
    """
    Calculate Body Mass Index (BMI).

    Args:
        weight: Weight in kilograms
        height: Height in meters

    Returns:
        BMI value as a float

    Example:
        >>> calculate_bmi(70, 1.75)
        22.857142857142858
    """
    return weight / (height ** 2)

# Access the docstring:
print(calculate_bmi.__doc__)
help(calculate_bmi)     # Shows formatted documentation

# ------------------------------------------------------------
# 6.10 TYPE HINTS — Annotating Parameter Types
# ------------------------------------------------------------
# Type hints tell other developers (and tools) what types to expect.
# They don't enforce anything at runtime — they're for documentation.

def add(a: int, b: int) -> int:
    return a + b

def greet(name: str, times: int = 1) -> str:
    return f"Hello, {name}! " * times

def process(items: list[str]) -> dict[str, int]:
    return {item: len(item) for item in items}

# These hints help IDEs give you better autocomplete and error checking.

# ============================================================
# COMMON MISTAKES
# ============================================================

# MISTAKE 1: Forgetting return
# def add(a, b):
#     a + b          # No return! Returns None.
# Fix: return a + b

# MISTAKE 2: Mutable default argument
# def add_item(item, lst=[]):  # Shared between all calls!
#     lst.append(item)
# Fix: def add_item(item, lst=None): if lst is None: lst = []

# MISTAKE 3: Not using the return value
# result = print("hello")   # print() returns None!
# print(result)              # None

# MISTAKE 4: Modifying global without "global" keyword
# x = 10
# def change():
#     x = 20      # Creates a new LOCAL x, doesn't modify global
# change()
# print(x)        # Still 10!

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: Temperature converter
# Write functions: celsius_to_fahrenheit(c) and fahrenheit_to_celsius(f)
# F = C * 9/5 + 32
# C = (F - 32) * 5/9

# YOUR CODE HERE:


# EXERCISE 2: Password validator
# Write a function that checks if a password is valid:
# - At least 8 characters
# - Contains uppercase and lowercase
# - Contains at least one digit
# - Contains at least one special character (!@#$%^&*)

# YOUR CODE HERE:


# EXERCISE 3: List statistics
# Write a function that takes a list of numbers and returns
# a dict with: min, max, mean, median, and count.

# YOUR CODE HERE:


# ============================================================
# MINI PROJECT: Contact Book
# ============================================================
# Build a contact book with functions:
# 1. add_contact(contacts, name, phone, email)
# 2. search_contact(contacts, query)
# 3. delete_contact(contacts, name)
# 4. list_contacts(contacts)
# 5. Main loop with menu

# YOUR CODE HERE:


# SOLUTION:
def add_contact(contacts, name, phone, email=""):
    contacts[name] = {"phone": phone, "email": email}
    print(f"Added {name}")

def search_contact(contacts, query):
    results = []
    for name, info in contacts.items():
        if query.lower() in name.lower():
            results.append((name, info))
    return results

def delete_contact(contacts, name):
    if name in contacts:
        del contacts[name]
        print(f"Deleted {name}")
    else:
        print(f"{name} not found")

def list_contacts(contacts):
    if not contacts:
        print("No contacts")
        return
    for name, info in contacts.items():
        print(f"  {name}: {info['phone']}", end="")
        if info['email']:
            print(f" ({info['email']})")
        else:
            print()

contacts = {}
while True:
    print("\n1. Add | 2. Search | 3. Delete | 4. List | 5. Exit")
    choice = input("Choice: ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        email = input("Email (optional): ")
        add_contact(contacts, name, phone, email)
    elif choice == "2":
        query = input("Search: ")
        results = search_contact(contacts, query)
        for name, info in results:
            print(f"  {name}: {info['phone']}")
    elif choice == "3":
        name = input("Name to delete: ")
        delete_contact(contacts, name)
    elif choice == "4":
        list_contacts(contacts)
    elif choice == "5":
        break
