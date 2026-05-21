# ============================================================
# TOPIC 2: OPERATORS
# ============================================================
# Operators are symbols that perform operations on values.
# They are the building blocks of every computation.
# ============================================================

# ------------------------------------------------------------
# 2.1 ARITHMETIC OPERATORS — Math Operations
# ------------------------------------------------------------
# These work on numbers (int and float).

a = 15
b = 4

# Addition
print(a + b)       # Output: 19

# Subtraction
print(a - b)       # Output: 11

# Multiplication
print(a * b)       # Output: 60

# Division (always returns a float!)
print(a / b)       # Output: 3.75

# Floor Division (rounds DOWN to nearest integer)
print(a // b)      # Output: 3

# Modulo (remainder after division)
print(a % b)       # Output: 3 (15 / 4 = 3 remainder 3)

# Exponentiation (power)
print(a ** b)      # Output: 50625 (15 to the power of 4)

# PRACTICAL USES:
# - Modulo (%) is used to check if a number is even/odd:
number = 7
print(number % 2)  # Output: 1 (odd — remainder is 1)
# If number % 2 == 0 → even, else → odd

# - Floor division (//) is used to get whole groups:
cookies = 23
box_size = 6
full_boxes = cookies // box_size      # 3 full boxes
leftover = cookies % box_size         # 5 cookies left
print(f"{full_boxes} full boxes, {leftover} cookies left")

# - Exponent (**) for powers and roots:
square = 5 ** 2       # 25
cube = 3 ** 3         # 27
square_root = 25 ** 0.5  # 5.0 (power of 0.5 = square root)

# OPERATOR PRECEDENCE (order of operations):
# Python follows math rules: PEMDAS
# Parentheses → Exponents → Multiplication/Division → Addition/Subtraction

result = 2 + 3 * 4
print(result)        # Output: 14 (not 20! Multiplication first)

result = (2 + 3) * 4
print(result)        # Output: 20 (parentheses force addition first)

# When in doubt, use parentheses to make your intent clear!

# ------------------------------------------------------------
# 2.2 COMPARISON OPERATORS — Comparing Values
# ------------------------------------------------------------
# These compare two values and return True or False.

x = 10
y = 20

print(x == y)    # Equal to:               False
print(x != y)    # Not equal to:            True
print(x > y)     # Greater than:            False
print(x < y)     # Less than:               True
print(x >= y)    # Greater than or equal:   False
print(x <= y)    # Less than or equal:      True

# You can compare strings too (alphabetical order):
print("apple" < "banana")   # Output: True (a comes before b)
print("abc" == "abc")       # Output: True
print("Alice" == "alice")   # Output: False (case matters!)

# Chained comparisons (Python-specific, very clean):
age = 25
print(18 <= age <= 65)      # Output: True (same as 18 <= age and age <= 65)

# ------------------------------------------------------------
# 2.3 LOGICAL OPERATORS — Combining Conditions
# ------------------------------------------------------------
# and → True only if BOTH are True
# or  → True if AT LEAST ONE is True
# not → Reverses the boolean value

a = True
b = False

print(a and b)     # Output: False (both must be True)
print(a or b)      # Output: True  (at least one is True)
print(not a)       # Output: False (reverses True to False)

# REAL-WORLD EXAMPLE: Login validation
username = "admin"
password = "secret123"

# Both conditions must be True:
is_valid = username == "admin" and password == "secret123"
print(f"Login valid: {is_valid}")   # Output: Login valid: True

# Either condition is enough:
has_admin_role = True
has_moderator_role = False
can_delete = has_admin_role or has_moderator_role
print(f"Can delete: {can_delete}")  # Output: Can delete: True

# not inverts the result:
is_banned = False
can_post = not is_banned
print(f"Can post: {can_post}")      # Output: Can post: True

# SHORT-CIRCUIT EVALUATION:
# Python stops evaluating as soon as the result is determined.
# With "and": if first is False, second is never checked.
# With "or": if first is True, second is never checked.

def check():
    print("check() was called!")
    return True

# Here, check() is NEVER called because False and anything = False
result = False and check()
print(f"Result: {result}")   # Output: Result: False (no "check() was called!")

# Here, check() IS called because we need to know the second value:
result = True and check()
print(f"Result: {result}")
# Output: check() was called!
#         Result: True

# TRUTH TABLE:
# and: True  and True  → True
#      True  and False → False
#      False and True  → False
#      False and False → False
#
# or:  True  or True  → True
#      True  or False → True
#      False or True  → True
#      False or False → False

# ------------------------------------------------------------
# 2.4 ASSIGNMENT OPERATORS — Assigning and Updating Values
# ------------------------------------------------------------
# The basic assignment is = but there are shortcuts.

x = 10          # Basic assignment

x += 5          # Same as: x = x + 5    → x is now 15
print(x)        # Output: 15

x -= 3          # Same as: x = x - 3    → x is now 12
print(x)        # Output: 12

x *= 2          # Same as: x = x * 2    → x is now 24
print(x)        # Output: 24

x /= 4          # Same as: x = x / 4    → x is now 6.0
print(x)        # Output: 6.0

x //= 2         # Same as: x = x // 2   → x is now 3.0
print(x)        # Output: 3.0

x **= 3         # Same as: x = x ** 3   → x is now 27.0
print(x)        # Output: 27.0

x %= 5          # Same as: x = x % 5    → x is now 2.0
print(x)        # Output: 2.0

# WHY USE THESE?
# They are shorter and more readable.
# Counter example:
count = 0
count += 1   # Increment by 1
count += 1
count += 1
print(count)  # Output: 3

# ------------------------------------------------------------
# 2.5 IDENTITY OPERATORS — is and is not
# ------------------------------------------------------------
# "is" checks if two variables point to the SAME OBJECT in memory.
# "==" checks if two variables have the SAME VALUE.
# These are DIFFERENT!

a = [1, 2, 3]
b = [1, 2, 3]    # Same value, different object
c = a             # Same object as a

print(a == b)     # Output: True  (same value)
print(a is b)     # Output: False (different objects in memory)
print(a is c)     # Output: True  (same object — c points to a)

# When to use "is":
# The main use is comparing to None:
x = None
print(x is None)       # Correct way
print(x == None)       # Also works, but NOT recommended
# Why? Because "is" is faster and safer. Some objects override ==.

# ------------------------------------------------------------
# 2.6 MEMBERSHIP OPERATORS — in and not in
# ------------------------------------------------------------
# "in" checks if a value exists inside a collection.

fruits = ["apple", "banana", "cherry"]
print("apple" in fruits)       # Output: True
print("grape" in fruits)       # Output: False
print("grape" not in fruits)   # Output: True

# Works with strings too:
message = "Hello, World!"
print("World" in message)      # Output: True
print("world" in message)      # Output: False (case sensitive!)

# Works with dictionaries (checks KEYS):
person = {"name": "Alice", "age": 25}
print("name" in person)        # Output: True
print("Alice" in person)       # Output: False (checks keys, not values)
print("Alice" in person.values())  # Output: True (explicitly check values)

# PRACTICAL USE: Input validation
valid_colors = ["red", "green", "blue"]
user_input = "red"
if user_input in valid_colors:
    print("Valid color!")
else:
    print("Invalid color!")

# ------------------------------------------------------------
# 2.7 OPERATOR PRECEDENCE (Complete Order)
# ------------------------------------------------------------
# From highest to lowest priority:
# 1. ()           Parentheses
# 2. **           Exponentiation
# 3. +x, -x, ~x  Unary plus, minus, bitwise NOT
# 4. *, /, //, %  Multiplication, division, modulo
# 5. +, -         Addition, subtraction
# 6. ==, !=, <, >, <=, >=  Comparison
# 7. not          Logical NOT
# 8. and          Logical AND
# 9. or           Logical OR

# Example:
result = not True or False and True or False
# Step by step:
# not True → False
# False and True → False
# False or False → False
# False or False → False
print(result)  # Output: False

# TIP: When in doubt, use parentheses!
result = (not True) or (False and True) or False
print(result)  # Output: False

# ============================================================
# COMMON MISTAKES
# ============================================================

# MISTAKE 1: Confusing = and ==
# = is assignment (x = 5 means "put 5 in x")
# == is comparison (x == 5 means "is x equal to 5?")
# if x = 5:     # ERROR! Use == in conditions
# if x == 5:    # Correct

# MISTAKE 2: Integer division vs regular division
# 10 / 3   → 3.3333...  (float division, always returns float)
# 10 // 3  → 3          (floor division, rounds down)
# 10 % 3   → 1          (remainder)

# MISTAKE 3: Floating point comparison
# 0.1 + 0.2 == 0.3  → False!
# Use: abs(0.1 + 0.2 - 0.3) < 1e-9  → True

# MISTAKE 4: Using "is" for value comparison
# a = [1, 2, 3]
# b = [1, 2, 3]
# a is b  → False (different objects)
# a == b  → True  (same values)
# Use == for values, is only for None/True/False identity checks

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: Calculator
# Given two numbers, print the result of ALL arithmetic operations
# (+, -, *, /, //, %, **) with labels.

# YOUR CODE HERE:


# EXERCISE 2: Even/Odd Checker
# Write code that checks if a given number is even or odd
# using the modulo operator.

# YOUR CODE HERE:


# EXERCISE 3: Grade Calculator
# Given a score (0-100), determine the grade:
# A: 90-100, B: 80-89, C: 70-79, D: 60-69, F: below 60
# Use comparison operators and logical operators.

# YOUR CODE HERE:


# EXERCISE 4: Login Validator
# Check if username is "admin" AND password length is >= 8.
# Also check if the user is NOT banned.
# All three conditions must be True for login to succeed.

# YOUR CODE HERE:


# ============================================================
# MINI PROJECT: Tip Calculator
# ============================================================
# Build a tip calculator that:
# 1. Takes a bill amount
# 2. Calculates tips at 15%, 18%, and 20%
# 3. Shows the total for each tip percentage
# 4. Allows splitting the bill among N people
# 5. Shows per-person amounts

# YOUR CODE HERE (try it yourself!)


# SOLUTION:
bill = 85.50
people = 3

tip_15 = bill * 0.15
tip_18 = bill * 0.18
tip_20 = bill * 0.20

print("=" * 45)
print("TIP CALCULATOR")
print("=" * 45)
print(f"Bill Amount:  ${bill:.2f}")
print(f"People:       {people}")
print("-" * 45)
print(f"15% tip: ${tip_15:.2f} | Total: ${bill + tip_15:.2f} | Per person: ${(bill + tip_15) / people:.2f}")
print(f"18% tip: ${tip_18:.2f} | Total: ${bill + tip_18:.2f} | Per person: ${(bill + tip_18) / people:.2f}")
print(f"20% tip: ${tip_20:.2f} | Total: ${bill + tip_20:.2f} | Per person: ${(bill + tip_20) / people:.2f}")
print("=" * 45)
