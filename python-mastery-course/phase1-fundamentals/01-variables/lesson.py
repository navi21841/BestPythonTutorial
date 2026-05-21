# ============================================================
# TOPIC 1: VARIABLES AND DATA TYPES
# ============================================================
# Variables are containers that store data.
# Think of them as labeled boxes where you put information.
#
# In Python, you don't need to declare the type — Python figures it out.
# This is called "dynamic typing."
# ============================================================

# ------------------------------------------------------------
# 1.1 CREATING VARIABLES
# ------------------------------------------------------------
# Rule: variable_name = value
# The "=" sign means "assign" — it puts the value INTO the variable.

name = "Alice"          # A string (text) — always in quotes
age = 25                # An integer (whole number) — no quotes
height = 5.7            # A float (decimal number) — has a dot
is_student = True       # A boolean (True/False) — no quotes, capital T/F

# Let's print them to see what we stored:
print(name)         # Output: Alice
print(age)          # Output: 25
print(height)       # Output: 5.7
print(is_student)   # Output: True

# ------------------------------------------------------------
# 1.2 VARIABLE NAMING RULES
# ------------------------------------------------------------
# VALID names:
user_name = "Bob"           # snake_case (Python convention)
privateVar = "secret"      # camelCase (works, but not Python style)
_count = 0                 # underscore prefix (convention for "private")
MAX_SIZE = 100             # ALL_CAPS for constants (convention)

# INVALID names (these would cause errors):
# 2name = "error"          # Can't start with a number
# my-name = "error"        # Can't have hyphens
# my name = "error"        # Can't have spaces
# class = "error"          # Can't use reserved keywords

# BEST PRACTICE: Use snake_case for variables in Python
# Why? It's the standard. Other Python developers expect it.
# When in doubt, follow PEP 8 (Python's style guide).

# ------------------------------------------------------------
# 1.3 INTEGER (int) — Whole Numbers
# ------------------------------------------------------------
# Integers are whole numbers — no decimal point.
# They can be positive, negative, or zero.

count = 10
negative = -5
zero = 0
big_number = 1_000_000    # Underscores make big numbers readable (Python 3.6+)

print(count)         # Output: 10
print(big_number)    # Output: 1000000 (underscores are ignored by Python)

# Python integers have NO size limit — they can be as large as you want:
huge = 99999999999999999999999999999999
print(huge)          # Works perfectly. Other languages would crash.

# ------------------------------------------------------------
# 1.4 FLOAT (float) — Decimal Numbers
# ------------------------------------------------------------
# Floats are numbers with a decimal point.
# They are used for measurements, prices, percentages, etc.

price = 19.99
temperature = -3.5
pi = 3.14159

print(price)         # Output: 19.99
print(temperature)   # Output: -3.5

# WARNING: Floats can have tiny precision errors:
result = 0.1 + 0.2
print(result)        # Output: 0.30000000000000004 (not exactly 0.3!)
# Why? Computers store floats in binary, and some decimals can't be
# represented exactly in binary. This is normal in ALL programming languages.
# For money calculations, use the `decimal` module (covered later).

# ------------------------------------------------------------
# 1.5 STRING (str) — Text
# ------------------------------------------------------------
# Strings are sequences of characters (text).
# You can use single quotes, double quotes, or triple quotes.

single = 'Hello'           # Single quotes
double = "Hello"           # Double quotes (preferred by convention)
multi = """This is
a multi-line
string."""                 # Triple quotes for multi-line strings

# They are all the same type:
print(type(single))    # Output: <class 'str'>
print(type(double))    # Output: <class 'str'>
print(type(multi))     # Output: <class 'str'>

# Strings can contain special characters with backslash (\):
tab = "Name:\tAlice"       # \t = tab
new_line = "Line 1\nLine 2"  # \n = new line
escaped_quote = "She said \"hello\""  # \" = quote inside quotes
backslash = "C:\\Users\\path"  # \\ = actual backslash

print(tab)
print(new_line)
print(escaped_quote)
print(backslash)

# F-strings (formatted strings) — the modern way to build strings:
name = "Alice"
age = 25
message = f"My name is {name} and I am {age} years old."
print(message)   # Output: My name is Alice and I am 25 years old.

# You can put any expression inside {}:
price = 49.99
print(f"Total: ${price * 1.08:.2f}")  # Output: Total: $53.99
# :.2f means "format as float with 2 decimal places"

# ------------------------------------------------------------
# 1.6 BOOLEAN (bool) — True or False
# ------------------------------------------------------------
# Booleans represent truth values. Only two options: True or False.
# Notice the capital T and F — this matters!

is_active = True
is_admin = False

print(is_active)    # Output: True
print(is_admin)     # Output: False

# Booleans come from comparisons:
x = 10
print(x > 5)        # Output: True
print(x == 20)      # Output: False
print(x != 10)      # Output: False

# Truthy and Falsy values — Python treats some values as True/False:
# Falsy values (evaluate to False in conditions):
#   0, 0.0, "", [], {}, (), None, False
# Everything else is Truthy (evaluates to True):
#   Any non-zero number, non-empty string, non-empty list, etc.

print(bool(0))       # Output: False
print(bool(1))       # Output: True
print(bool(""))      # Output: False
print(bool("hello")) # Output: True
print(bool([]))      # Output: False
print(bool([1,2]))   # Output: True

# ------------------------------------------------------------
# 1.7 LIST — Ordered, Mutable Collection
# ------------------------------------------------------------
# A list is an ordered collection of items.
# "Ordered" means items stay in the order you put them in.
# "Mutable" means you can change it after creating it.
# Lists use square brackets []

fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", True, 3.14]    # Can mix types (but usually don't)
empty = []

print(fruits)        # Output: ['apple', 'banana', 'cherry']
print(fruits[0])     # Output: apple (indexing starts at 0!)
print(fruits[-1])    # Output: cherry (negative index counts from end)

# Lists are mutable — you can change them:
fruits.append("date")        # Add item to end
print(fruits)        # Output: ['apple', 'banana', 'cherry', 'date']

fruits[1] = "blueberry"      # Change item at index 1
print(fruits)        # Output: ['apple', 'blueberry', 'cherry', 'date']

# ------------------------------------------------------------
# 1.8 TUPLE — Ordered, Immutable Collection
# ------------------------------------------------------------
# A tuple is like a list, but you CANNOT change it after creating it.
# "Immutable" means fixed — no adding, removing, or changing items.
# Tuples use parentheses ()

coordinates = (10, 20)
colors = ("red", "green", "blue")

print(coordinates)       # Output: (10, 20)
print(colors[0])         # Output: red
print(colors[-1])        # Output: blue

# You CANNOT modify a tuple:
# coordinates[0] = 99    # ERROR! Tuples are immutable.

# When to use tuples vs lists:
# - Use tuples when data shouldn't change (coordinates, RGB values, config)
# - Use lists when you need to add/remove/modify items
# - Tuples are slightly faster and use less memory

# ------------------------------------------------------------
# 1.9 SET — Unordered, Unique Collection
# ------------------------------------------------------------
# A set is an unordered collection of UNIQUE items.
# "Unordered" means no indexing — you can't do set[0].
# "Unique" means duplicates are automatically removed.
# Sets use curly braces {}

unique_numbers = {1, 2, 3, 3, 3, 4, 4, 5}
print(unique_numbers)    # Output: {1, 2, 3, 4, 5} — duplicates removed!

# Sets are great for removing duplicates:
names = ["Alice", "Bob", "Alice", "Charlie", "Bob"]
unique_names = set(names)
print(unique_names)      # Output: {'Alice', 'Bob', 'Charlie'}

# Set operations:
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

print(set_a & set_b)     # Intersection: {3, 4} (items in both)
print(set_a | set_b)     # Union: {1, 2, 3, 4, 5, 6} (all items)
print(set_a - set_b)     # Difference: {1, 2} (in A but not in B)

# You CANNOT index a set:
# print(unique_numbers[0])   # ERROR! Sets are unordered.

# ------------------------------------------------------------
# 1.10 DICTIONARY (dict) — Key-Value Pairs
# ------------------------------------------------------------
# A dictionary stores data as key-value pairs.
# Think of it like a real dictionary: word (key) -> definition (value)
# Dictionaries use curly braces {} with colons :

person = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}

print(person)              # Output: {'name': 'Alice', 'age': 25, 'city': 'New York'}
print(person["name"])      # Output: Alice (access value by key)
print(person["age"])       # Output: 25

# Add or modify entries:
person["email"] = "alice@example.com"  # Add new key
person["age"] = 26                     # Modify existing key
print(person)

# Dictionaries are the MOST USED data structure in Python.
# You'll use them everywhere: APIs, configs, data processing, etc.

# ------------------------------------------------------------
# 1.11 TYPE CONVERSION (Casting)
# ------------------------------------------------------------
# You can convert between types using int(), float(), str(), etc.

# String to Integer:
age_str = "25"
age_num = int(age_str)       # Convert string "25" to integer 25
print(age_num + 5)           # Output: 30 (now we can do math!)

# Integer to String:
count = 100
count_str = str(count)       # Convert integer 100 to string "100"
print("Count: " + count_str) # Output: Count: 100 (now we can concatenate)

# Float to Integer (truncates, doesn't round):
price = 19.99
price_int = int(price)       # Becomes 19, not 20!
print(price_int)             # Output: 19

# Integer to Float:
x = 5
y = float(x)                 # Becomes 5.0
print(y)                     # Output: 5.0

# String to Float:
pi_str = "3.14"
pi_num = float(pi_str)
print(pi_num + 1)            # Output: 4.14

# List to Set (removes duplicates):
numbers = [1, 2, 2, 3, 3, 3]
unique = set(numbers)
print(unique)                # Output: {1, 2, 3}

# Set back to List:
unique_list = list(unique)
print(unique_list)           # Output: [1, 2, 3] (order may vary)

# Dictionary to list of keys:
person = {"name": "Alice", "age": 25}
keys = list(person.keys())
print(keys)                  # Output: ['name', 'age']

# Dictionary to list of values:
values = list(person.values())
print(values)                # Output: ['Alice', 25]

# ------------------------------------------------------------
# 1.12 type() AND isinstance() — Checking Types
# ------------------------------------------------------------
# type() tells you exactly what type a variable is:
x = 42
print(type(x))               # Output: <class 'int'>
print(type("hello"))         # Output: <class 'str'>
print(type([1, 2, 3]))       # Output: <class 'list'>
print(type(True))            # Output: <class 'bool'>
print(type(None))            # Output: <class 'NoneType'>

# isinstance() checks if a variable is a certain type:
x = 42
print(isinstance(x, int))   # Output: True
print(isinstance(x, str))   # Output: False

# isinstance() is preferred over type() for checking because it
# handles inheritance correctly (covered in OOP section).

# ------------------------------------------------------------
# 1.13 None — The Absence of Value
# ------------------------------------------------------------
# None is a special value that means "nothing" or "no value."
# It is NOT the same as 0, False, or "".

result = None
print(result)                # Output: None
print(type(result))          # Output: <class 'NoneType'>

# None is often used as a default value:
def get_user(name=None):
    if name is None:
        return "Anonymous"
    return name

print(get_user())            # Output: Anonymous
print(get_user("Alice"))     # Output: Alice

# Use "is None" and "is not None" (not == None):
x = None
if x is None:
    print("x has no value")  # This runs

if x is not None:
    print("x has a value")   # This does NOT run

# ============================================================
# COMMON MISTAKES
# ============================================================

# MISTAKE 1: Using = instead of == for comparison
# x = 5       (assignment — puts 5 into x)
# x == 5      (comparison — checks if x equals 5)

# MISTAKE 2: Wrong capitalization for booleans
# True  (correct)
# true  (error — Python doesn't recognize this)
# TRUE  (error — Python doesn't recognize this)

# MISTAKE 3: Mixing up mutable and immutable
# my_list = [1, 2, 3]   → Can change (mutable)
# my_tuple = (1, 2, 3)  → Cannot change (immutable)
# my_list[0] = 99       → Works!
# my_tuple[0] = 99      → ERROR!

# MISTAKE 4: Forgetting that indexing starts at 0
# fruits = ["apple", "banana", "cherry"]
# fruits[0]  → "apple"   (first item)
# fruits[1]  → "banana"  (second item)
# fruits[3]  → ERROR!    (only 3 items, max index is 2)

# MISTAKE 5: Comparing floats directly
# 0.1 + 0.2 == 0.3  → False! (floating point precision issue)
# Use: abs(0.1 + 0.2 - 0.3) < 0.0001  → True

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: Create variables for a book
# Create variables: title (str), author (str), pages (int),
# price (float), is_available (bool)
# Print each variable with a description using f-strings.

# YOUR CODE HERE:


# EXERCISE 2: Type conversion
# Given: user_input = "42.5"
# Convert it to a float, multiply by 2, then convert the
# result back to a string and print "Result: 85.0"

# YOUR CODE HERE:


# EXERCISE 3: Working with collections
# Create a list of 5 favorite movies
# Create a dictionary with your name, age, and hobby
# Create a set from a list that has duplicates
# Print everything.

# YOUR CODE HERE:


# EXERCISE 4: Build a simple profile
# Create a dictionary with keys: name, age, skills (list),
# is_employed (bool), address (nested dict with city and country)
# Print specific values from it.

# YOUR CODE HERE:


# ============================================================
# MINI PROJECT: Student Grade Tracker
# ============================================================
# Build a program that:
# 1. Stores a student's name and 3 test scores
# 2. Calculates the average score
# 3. Determines the letter grade (A: 90+, B: 80+, C: 70+, D: 60+, F: below 60)
# 4. Prints a formatted report card

# YOUR CODE HERE (try it yourself before looking at the solution!)


# ============================================================
# SOLUTION TO MINI PROJECT (scroll down after trying!)
# ============================================================
# ...
# ...
# ...
# ...
# ...
# Here's one way to solve it:

student_name = "Alice Johnson"
score1 = 92
score2 = 87
score3 = 78

average = (score1 + score2 + score3) / 3

if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"

print("=" * 40)
print(f"STUDENT REPORT CARD")
print("=" * 40)
print(f"Name:    {student_name}")
print(f"Score 1: {score1}")
print(f"Score 2: {score2}")
print(f"Score 3: {score3}")
print(f"Average: {average:.1f}")
print(f"Grade:   {grade}")
print("=" * 40)
