# ============================================================
# TOPIC 10: DICTIONARIES DEEP DIVE
# ============================================================
# Dictionaries are Python's most important data structure.
# They store key-value pairs and are used EVERYWHERE:
# APIs, configs, data processing, JSON, objects, etc.
# ============================================================

# ------------------------------------------------------------
# 10.1 CREATING DICTIONARIES
# ------------------------------------------------------------

# Direct:
person = {"name": "Alice", "age": 25, "city": "NYC"}

# Empty dict:
empty = {}
empty = dict()

# From list of pairs:
pairs = [("name", "Alice"), ("age", 25)]
person = dict(pairs)
print(person)  # {'name': 'Alice', 'age': 25}

# Dict comprehension:
squares = {x: x**2 for x in range(6)}
print(squares)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# From two lists:
keys = ["name", "age", "city"]
values = ["Alice", 25, "NYC"]
person = dict(zip(keys, values))
print(person)  # {'name': 'Alice', 'age': 25, 'city': 'NYC'}

# dict.fromkeys():
defaults = dict.fromkeys(["a", "b", "c"], 0)
print(defaults)  # {'a': 0, 'b': 0, 'c': 0}

# ------------------------------------------------------------
# 10.2 ACCESSING VALUES
# ------------------------------------------------------------
person = {"name": "Alice", "age": 25, "city": "NYC"}

# Bracket notation:
print(person["name"])      # Alice
# print(person["email"])   # KeyError! Key doesn't exist.

# .get() — Safe access with default:
print(person.get("name"))           # Alice
print(person.get("email"))          # None (no error)
print(person.get("email", "N/A"))   # N/A (custom default)

# ------------------------------------------------------------
# 10.3 ADDING AND UPDATING
# ------------------------------------------------------------
person = {"name": "Alice", "age": 25}

# Add/update with bracket notation:
person["email"] = "alice@example.com"   # Add new key
person["age"] = 26                      # Update existing
print(person)

# .update() — Merge another dict:
person.update({"city": "NYC", "age": 27})
print(person)

# setdefault — Get value or set default if missing:
result = person.setdefault("phone", "555-0100")
print(result)    # 555-0100 (was set)
print(person.setdefault("phone", "999-9999"))
# 555-0100 (already exists, not changed)

# ------------------------------------------------------------
# 10.4 REMOVING ITEMS
# ------------------------------------------------------------
person = {"name": "Alice", "age": 25, "city": "NYC", "email": "a@b.com"}

# del — Delete a key:
del person["email"]
print(person)

# .pop() — Remove and return value:
age = person.pop("age")
print(age)       # 25
print(person)

# .popitem() — Remove and return last item:
last = person.popitem()
print(last)      # ('city', 'NYC')
print(person)

# .clear() — Remove everything:
person.clear()
print(person)    # {}

# ------------------------------------------------------------
# 10.5 ITERATING OVER DICTIONARIES
# ------------------------------------------------------------
person = {"name": "Alice", "age": 25, "city": "NYC"}

# Iterate over keys:
for key in person:
    print(key)

# Iterate over values:
for value in person.values():
    print(value)

# Iterate over key-value pairs:
for key, value in person.items():
    print(f"{key}: {value}")

# ------------------------------------------------------------
# 10.6 DICTIONARY METHODS
# ------------------------------------------------------------
person = {"name": "Alice", "age": 25, "city": "NYC"}

# .keys() — Get all keys:
print(list(person.keys()))    # ['name', 'age', 'city']

# .values() — Get all values:
print(list(person.values()))  # ['Alice', 25, 'NYC']

# .items() — Get all pairs:
print(list(person.items()))   # [('name', 'Alice'), ('age', 25), ('city', 'NYC')]

# Checking existence:
print("name" in person)       # True
print("email" in person)      # False

# ------------------------------------------------------------
# 10.7 NESTED DICTIONARIES
# ------------------------------------------------------------
# Dictionaries inside dictionaries — extremely common.

company = {
    "name": "TechCorp",
    "employees": {
        "alice": {
            "role": "Engineer",
            "skills": ["Python", "SQL"],
            "salary": 95000
        },
        "bob": {
            "role": "Designer",
            "skills": ["Figma", "CSS"],
            "salary": 85000
        }
    },
    "location": "NYC"
}

# Accessing nested values:
print(company["employees"]["alice"]["role"])        # Engineer
print(company["employees"]["alice"]["skills"][0])   # Python

# Safe nested access with get():
role = company.get("employees", {}).get("alice", {}).get("role", "Unknown")
print(role)

# ------------------------------------------------------------
# 10.8 PRACTICAL DICTIONARY PATTERNS
# ------------------------------------------------------------

# Pattern 1: Counting occurrences
text = "hello world"
char_count = {}
for char in text:
    char_count[char] = char_count.get(char, 0) + 1
print(char_count)  # {'h': 1, 'e': 1, 'l': 3, ...}

# With Counter (cleaner):
from collections import Counter
char_count = Counter(text)
print(char_count)

# Pattern 2: Grouping data
students = [
    ("Alice", "A"),
    ("Bob", "B"),
    ("Charlie", "A"),
    ("Diana", "B"),
    ("Eve", "A"),
]

by_grade = {}
for name, grade in students:
    by_grade.setdefault(grade, []).append(name)
print(by_grade)  # {'A': ['Alice', 'Charlie', 'Eve'], 'B': ['Bob', 'Diana']}

# Pattern 3: Merging dictionaries
defaults = {"color": "blue", "size": "medium", "font": "Arial"}
user_prefs = {"color": "red", "size": "large"}

# Python 3.9+:
# config = defaults | user_prefs

# Compatible:
config = {**defaults, **user_prefs}
print(config)  # {'color': 'red', 'size': 'large', 'font': 'Arial'}

# Pattern 4: Inverting a dict (swap keys and values):
original = {"a": 1, "b": 2, "c": 3}
inverted = {v: k for k, v in original.items()}
print(inverted)  # {1: 'a', 2: 'b', 3: 'c'}

# Pattern 5: Filtering a dict:
prices = {"apple": 1.0, "banana": 0.5, "cherry": 2.0, "date": 3.0}
expensive = {k: v for k, v in prices.items() if v > 1.0}
print(expensive)  # {'cherry': 2.0, 'date': 3.0}

# ============================================================
# COMMON MISTAKES
# ============================================================

# MISTAKE 1: KeyError on missing key
# d = {"a": 1}
# print(d["b"])  # KeyError!
# Fix: use d.get("b") or d.get("b", default)

# MISTAKE 2: Modifying dict while iterating
# for key in my_dict:
#     if some_condition:
#         del my_dict[key]  # RuntimeError!
# Fix: iterate over a copy: for key in list(my_dict.keys())

# MISTAKE 3: Assuming order (pre-Python 3.7)
# In Python 3.7+, dicts ARE ordered. But if you need guaranteed
# order across all implementations, use collections.OrderedDict.

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: Word frequency counter
# Given a text string, count the frequency of each word.
# Ignore case and punctuation.

# YOUR CODE HERE:


# EXERCISE 2: Dictionary merger
# Write a function that deeply merges two nested dictionaries.

# YOUR CODE HERE:


# EXERCISE 3: Config manager
# Build a config system that:
# - Loads defaults
# - Overrides with user settings
# - Supports nested keys like "database.host"

# YOUR CODE HERE:


# ============================================================
# MINI PROJECT: Inventory System
# ============================================================
# Build an inventory system:
# 1. Add products with name, price, quantity
# 2. Update quantities
# 3. Calculate total inventory value
# 4. Find low-stock items
# 5. Generate reports

# YOUR CODE HERE:


# SOLUTION:
inventory = {}

def add_product(name, price, quantity):
    inventory[name] = {"price": price, "quantity": quantity}
    print(f"Added {name}")

def update_quantity(name, change):
    if name in inventory:
        inventory[name]["quantity"] += change
        if inventory[name]["quantity"] < 0:
            inventory[name]["quantity"] = 0
    else:
        print(f"{name} not found")

def total_value():
    return sum(item["price"] * item["quantity"] for item in inventory.values())

def low_stock(threshold=10):
    return {name: item for name, item in inventory.items() if item["quantity"] < threshold}

def report():
    print("\n" + "=" * 50)
    print("INVENTORY REPORT")
    print("=" * 50)
    print(f"{'Product':<15} {'Price':>10} {'Qty':>10} {'Value':>10}")
    print("-" * 50)
    for name, item in inventory.items():
        value = item["price"] * item["quantity"]
        print(f"{name:<15} ${item['price']:>9.2f} {item['quantity']:>10} ${value:>9.2f}")
    print("-" * 50)
    print(f"{'Total Value:':<35} ${total_value():>9.2f}")
    print("=" * 50)

# Example usage:
add_product("Laptop", 999.99, 15)
add_product("Mouse", 29.99, 50)
add_product("Keyboard", 79.99, 8)
add_product("Monitor", 349.99, 5)

update_quantity("Mouse", -10)

report()

low = low_stock(10)
print(f"\nLow stock items: {list(low.keys())}")
