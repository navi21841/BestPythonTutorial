# ============================================================
# TOPIC 7: ERROR HANDLING
# ============================================================
# Errors happen. Programs crash. Users type bad data.
# Files don't exist. Networks go down.
# Error handling lets you deal with problems gracefully
# instead of letting your program crash.
# ============================================================

# ------------------------------------------------------------
# 7.1 TYPES OF ERRORS
# ------------------------------------------------------------

# SYNTAX ERROR — Code is written wrong:
# print("Hello"      # Missing closing parenthesis
# if True             # Missing colon

# RUNTIME ERROR — Code is valid but something goes wrong:
# print(1 / 0)        # ZeroDivisionError
# print(int("abc"))   # ValueError
# print(undefined)    # NameError

# LOGIC ERROR — Code runs but gives wrong result:
# average = (a + b) / 3    # Should divide by 2, not 3

# ------------------------------------------------------------
# 7.2 try-except — Catching Errors
# ------------------------------------------------------------
# "Try this code. If it fails, handle the error."

# Basic try-except:
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
# Output: Cannot divide by zero!

# Catching specific errors:
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print(f"Result: {result}")
except ValueError:
    print("That's not a valid number!")
except ZeroDivisionError:
    print("Cannot divide by zero!")

# Catching multiple errors in one block:
try:
    # Some risky code
    pass
except (ValueError, TypeError) as e:
    print(f"Error: {e}")

# Catching any error (use sparingly):
try:
    # Some risky code
    pass
except Exception as e:
    print(f"Something went wrong: {e}")

# ------------------------------------------------------------
# 7.3 Getting Error Details
# ------------------------------------------------------------
# Use "as" to capture the error object:

try:
    result = int("abc")
except ValueError as e:
    print(f"Error type: {type(e).__name__}")
    print(f"Error message: {e}")
    print(f"Error args: {e.args}")

# Output:
# Error type: ValueError
# Error message: invalid literal for int() with base 10: 'abc'
# Error args: ("invalid literal for int() with base 10: 'abc'",)

# ------------------------------------------------------------
# 7.4 try-except-else-finally
# ------------------------------------------------------------
# The complete try-except structure:

def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Division by zero")
        return None
    except TypeError:
        print("Error: Invalid types")
        return None
    else:
        # Runs ONLY if no exception occurred
        print(f"Division successful: {result}")
        return result
    finally:
        # ALWAYS runs, whether there was an error or not
        print("Division operation completed")

print(safe_divide(10, 3))
print("---")
print(safe_divide(10, 0))
print("---")
print(safe_divide("10", 3))

# ------------------------------------------------------------
# 7.5 RAISING EXCEPTIONS
# ------------------------------------------------------------
# You can create your own errors with "raise":

def set_age(age):
    if not isinstance(age, int):
        raise TypeError("Age must be an integer")
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age > 150:
        raise ValueError("Age seems unrealistic")
    print(f"Age set to {age}")

try:
    set_age(25)        # Works fine
    set_age(-5)        # Raises ValueError
except ValueError as e:
    print(f"Error: {e}")

# Re-raising exceptions:
def process_data(data):
    try:
        result = int(data)
    except ValueError:
        print("Logging: Invalid data received")
        raise          # Re-raises the same exception

try:
    process_data("abc")
except ValueError as e:
    print(f"Caught: {e}")

# ------------------------------------------------------------
# 7.6 CUSTOM EXCEPTIONS
# ------------------------------------------------------------
# You can create your own exception types for your application:

class InsufficientFundsError(Exception):
    """Raised when withdrawal amount exceeds balance."""
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"Cannot withdraw ${amount}. Balance: ${balance}")

class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)
        self.balance -= amount
        return self.balance

account = BankAccount(100)
try:
    account.withdraw(150)
except InsufficientFundsError as e:
    print(f"Error: {e}")
    print(f"Tried to withdraw: ${e.amount}")
    print(f"Available balance: ${e.balance}")

# ------------------------------------------------------------
# 7.7 COMMON EXCEPTION TYPES
# ------------------------------------------------------------
# ValueError     — Wrong value (int("abc"))
# TypeError      — Wrong type ("hello" + 5)
# KeyError       — Dict key not found (d["missing"])
# IndexError     — List index out of range ([1,2][5])
# FileNotFoundError — File doesn't exist
# ZeroDivisionError — Division by zero
# AttributeError — No such attribute ("hello".foo)
# ImportError    — Can't import module
# NameError      — Variable not defined
# RuntimeError   — General runtime error

# Example of each:
examples = [
    ("ValueError", lambda: int("abc")),
    ("TypeError", lambda: "hello" + 5),
    ("KeyError", lambda: {"a": 1}["b"]),
    ("IndexError", lambda: [1, 2, 3][10]),
    ("ZeroDivisionError", lambda: 1 / 0),
    ("NameError", lambda: undefined_variable),
]

for name, func in examples:
    try:
        func()
    except Exception as e:
        print(f"{name}: {e}")

# ------------------------------------------------------------
# 7.8 PRACTICAL ERROR HANDLING PATTERNS
# ------------------------------------------------------------

# Pattern 1: Retry logic
import time

def fetch_data(url, max_retries=3):
    for attempt in range(max_retries):
        try:
            # Simulated network request
            if attempt < 2:
                raise ConnectionError("Network timeout")
            return {"data": "success"}
        except ConnectionError as e:
            print(f"Attempt {attempt + 1} failed: {e}")
            if attempt < max_retries - 1:
                time.sleep(1)  # Wait before retry
    return None

result = fetch_data("http://example.com")
print(f"Result: {result}")

# Pattern 2: Default values on error
def safe_int(value, default=0):
    try:
        return int(value)
    except (ValueError, TypeError):
        return default

print(safe_int("42"))      # 42
print(safe_int("abc"))     # 0
print(safe_int(None))      # 0
print(safe_int("abc", -1)) # -1

# Pattern 3: Context manager with error handling
def read_file_safe(path):
    try:
        with open(path, "r") as f:
            return f.read()
    except FileNotFoundError:
        print(f"File not found: {path}")
        return None
    except PermissionError:
        print(f"Permission denied: {path}")
        return None

# Pattern 4: Validation chain
def validate_user_input(data):
    errors = []

    if not data.get("name"):
        errors.append("Name is required")
    elif len(data["name"]) < 2:
        errors.append("Name must be at least 2 characters")

    if not data.get("email"):
        errors.append("Email is required")
    elif "@" not in data["email"]:
        errors.append("Invalid email format")

    if data.get("age"):
        try:
            age = int(data["age"])
            if age < 0 or age > 150:
                errors.append("Age must be between 0 and 150")
        except ValueError:
            errors.append("Age must be a number")

    return errors

# Test validation:
test_data = {"name": "A", "email": "invalid", "age": "abc"}
errors = validate_user_input(test_data)
for error in errors:
    print(f"  - {error}")

# ------------------------------------------------------------
# 7.9 DEBUGGING TECHNIQUES
# ------------------------------------------------------------

# Technique 1: Print debugging
def buggy_function(data):
    print(f"DEBUG: data = {data}")        # See what you received
    print(f"DEBUG: type = {type(data)}")  # See the type
    result = process(data)
    print(f"DEBUG: result = {result}")    # See what you computed
    return result

# Technique 2: Using assert for sanity checks
def calculate_average(numbers):
    assert len(numbers) > 0, "List cannot be empty"
    assert all(isinstance(n, (int, float)) for n in numbers), "All items must be numbers"
    return sum(numbers) / len(numbers)

try:
    print(calculate_average([1, 2, 3, 4, 5]))
    print(calculate_average([]))  # Triggers assert
except AssertionError as e:
    print(f"Assertion failed: {e}")

# Technique 3: Traceback reading
# When an error occurs, Python shows a traceback:
# Traceback (most recent call last):
#   File "script.py", line 10, in <module>    ← Where it happened
#     result = 10 / 0                          ← The code that failed
# ZeroDivisionError: division by zero          ← What went wrong
#
# Read tracebacks from BOTTOM to TOP:
# 1. What error happened? (bottom line)
# 2. Where did it happen? (file and line number)
# 3. What called that code? (trace up the call stack)

# ============================================================
# COMMON MISTAKES
# ============================================================

# MISTAKE 1: Catching too broadly
# try:
#     # lots of code
# except Exception:     # Catches EVERYTHING — hides bugs
#     pass
# Fix: Catch specific exceptions

# MISTAKE 2: Empty except block
# try:
#     risky_operation()
# except:
#     pass             # Silently swallows errors — very bad!
# Fix: At minimum, log the error

# MISTAKE 3: Using try-except for flow control
# BAD:
# try:
#     value = my_dict[key]
# except KeyError:
#     value = default
# GOOD:
# value = my_dict.get(key, default)

# MISTAKE 4: Forgetting finally runs even on return
# def example():
#     try:
#         return "hello"
#     finally:
#         print("This still runs!")  # Yes, even before the return

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: Safe input
# Write a function that asks the user for a number and keeps
# asking until they provide a valid one.

# YOUR CODE HERE:


# EXERCISE 2: File reader
# Write a function that reads a file and handles:
# - FileNotFoundError
# - PermissionError
# - Empty file
# Returns the content or None.

# YOUR CODE HERE:


# EXERCISE 3: Custom exception
# Create a custom exception called "InvalidEmailError"
# Write a function that validates email format and raises it.

# YOUR CODE HERE:


# ============================================================
# MINI PROJECT: Robust Calculator
# ============================================================
# Build a calculator that:
# 1. Never crashes regardless of input
# 2. Handles all types of errors gracefully
# 3. Logs errors to a file
# 4. Allows retry on error
# 5. Supports: +, -, *, /, **, sqrt

# YOUR CODE HERE:


# SOLUTION:
import math
from datetime import datetime

def log_error(error_msg):
    with open("error_log.txt", "a") as f:
        f.write(f"{datetime.now()}: {error_msg}\n")

def safe_calculate(expression):
    try:
        # Parse: "5 + 3" or "5 ** 2" or "sqrt 25"
        parts = expression.strip().split()

        if parts[0].lower() == "sqrt":
            num = float(parts[1])
            if num < 0:
                raise ValueError("Cannot take square root of negative number")
            return math.sqrt(num)

        num1 = float(parts[0])
        op = parts[1]
        num2 = float(parts[2])

        if op == "+":
            return num1 + num2
        elif op == "-":
            return num1 - num2
        elif op == "*":
            return num1 * num2
        elif op == "/":
            if num2 == 0:
                raise ZeroDivisionError("Division by zero")
            return num1 / num2
        elif op == "**":
            return num1 ** num2
        else:
            raise ValueError(f"Unknown operator: {op}")

    except (ValueError, IndexError, ZeroDivisionError) as e:
        error_msg = f"Error calculating '{expression}': {e}"
        print(error_msg)
        log_error(error_msg)
        return None

# Main loop
while True:
    expr = input("\nEnter calculation (or 'quit'): ")
    if expr.lower() == "quit":
        break
    result = safe_calculate(expr)
    if result is not None:
        print(f"Result: {result}")
