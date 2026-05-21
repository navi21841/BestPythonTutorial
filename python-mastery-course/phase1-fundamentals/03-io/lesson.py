# ============================================================
# TOPIC 3: INPUT AND OUTPUT
# ============================================================
# Every program needs to communicate with the user.
# Output = showing information (print)
# Input = getting information from the user (input)
# ============================================================

# ------------------------------------------------------------
# 3.1 print() — Displaying Output
# ------------------------------------------------------------
# print() sends text to the terminal/console.

print("Hello, World!")          # Basic text
print(42)                       # Numbers
print(True)                     # Booleans
print(3.14)                     # Floats

# Printing multiple items (separated by spaces by default):
name = "Alice"
age = 25
print("Name:", name, "Age:", age)
# Output: Name: Alice Age: 25

# Custom separator with sep=:
print("2024", "05", "15", sep="-")
# Output: 2024-05-15

print("a", "b", "c", sep="")
# Output: abc (no separator)

# Custom end with end=:
# By default, print() adds a newline (\n) at the end.
print("Hello", end=" ")
print("World")
# Output: Hello World (on the same line)

# Printing on multiple lines:
print("Line 1\nLine 2\nLine 3")
# Output:
# Line 1
# Line 2
# Line 3

# Triple-quoted strings for multi-line:
print("""This is
a multi-line
print statement""")

# ------------------------------------------------------------
# 3.2 F-STRINGS — The Modern Way to Format Strings
# ------------------------------------------------------------
# F-strings (formatted string literals) are the BEST way to
# build strings in Python 3.6+. Prefix the string with f.

name = "Alice"
age = 25
height = 5.7

# Basic variable insertion:
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Height: {height}")

# Expressions inside {}:
print(f"Next year: {age + 1}")
print(f"Name uppercase: {name.upper()}")
print(f"Is adult: {age >= 18}")

# FORMAT SPECIFIERS — controlling how values look:
# Syntax: {value:format_spec}

# Float precision:
pi = 3.14159265
print(f"Pi: {pi:.2f}")          # Output: Pi: 3.14 (2 decimal places)
print(f"Pi: {pi:.4f}")          # Output: Pi: 3.1416 (4 decimal places)

# Width and alignment:
print(f"{'left':<10}|")         # Left-align, width 10
print(f"{'right':>10}|")        # Right-align, width 10
print(f"{'center':^10}|")       # Center, width 10

# Zero-padding numbers:
print(f"{42:05d}")              # Output: 00042 (5 digits, zero-padded)
print(f"{3.14:08.2f}")          # Output: 00003.14

# Thousands separator:
big = 1234567890
print(f"{big:,}")               # Output: 1,234,567,890
print(f"{big:_}")               # Output: 1_234_567_890

# Percentage:
ratio = 0.856
print(f"Success rate: {ratio:.1%}")   # Output: Success rate: 85.6%

# Practical example — a formatted receipt:
item = "Coffee"
price = 4.99
qty = 3
print(f"{'Item':<15} {'Qty':>5} {'Price':>10} {'Total':>10}")
print(f"{item:<15} {qty:>5} {'$' + f'{price:.2f}':>10} {'$' + f'{price * qty:.2f}':>10}")

# ------------------------------------------------------------
# 3.3 input() — Getting User Input
# ------------------------------------------------------------
# input() pauses the program and waits for the user to type.
# It ALWAYS returns a string, even if the user types a number.

# Basic input:
# name = input("What is your name? ")
# print(f"Hello, {name}!")

# IMPORTANT: input() returns a STRING:
# age = input("How old are you? ")   # Returns "25", not 25
# print(type(age))                    # <class 'str'>
# Convert to int: age = int(age)

# Proper way to get a number:
# age = int(input("How old are you? "))
# print(f"In 10 years, you'll be {age + 10}")

# Getting a float:
# price = float(input("Enter price: "))
# print(f"With tax: ${price * 1.08:.2f}")

# Getting yes/no input:
# answer = input("Continue? (yes/no): ").lower().strip()
# if answer == "yes":
#     print("Continuing...")
# .lower() converts to lowercase, .strip() removes extra spaces

# MULTIPLE INPUTS ON ONE LINE using split():
# x, y = input("Enter two numbers (space-separated): ").split()
# x, y = int(x), int(y)
# print(f"Sum: {x + y}")

# Cleaner version:
# x, y = map(int, input("Enter two numbers: ").split())
# map(int, ...) applies int() to each item

# ------------------------------------------------------------
# 3.4 PRACTICAL I/O PATTERNS
# ------------------------------------------------------------

# Pattern 1: Menu system
def show_menu():
    print("\n" + "=" * 30)
    print("   MAIN MENU")
    print("=" * 30)
    print("1. Start Game")
    print("2. Load Game")
    print("3. Settings")
    print("4. Exit")
    print("=" * 30)

# Uncomment to test:
# show_menu()
# choice = input("Select option (1-4): ")
# print(f"You selected: {choice}")

# Pattern 2: Input validation loop
def get_positive_number():
    while True:
        try:
            num = float(input("Enter a positive number: "))
            if num > 0:
                return num
            print("Number must be positive!")
        except ValueError:
            print("That's not a number!")

# Uncomment to test:
# result = get_positive_number()
# print(f"You entered: {result}")

# Pattern 3: Building a dynamic report
def build_report():
    lines = []
    lines.append("=" * 40)
    lines.append("DAILY REPORT")
    lines.append("=" * 40)

    # Uncomment these to make interactive:
    # date = input("Date: ")
    # lines.append(f"Date: {date}")
    # sales = int(input("Number of sales: "))
    # lines.append(f"Total sales: {sales}")

    lines.append("=" * 40)
    return "\n".join(lines)

# ------------------------------------------------------------
# 3.5 print() FORMATTING TRICKS
# ------------------------------------------------------------

# Creating visual separators:
print("=" * 50)          # 50 equals signs
print("-" * 50)          # 50 dashes
print("*" * 50)          # 50 asterisks

# Box drawing:
print("┌" + "─" * 20 + "┐")
print("│" + " Hello! ".center(20) + "│")
print("└" + "─" * 20 + "┘")

# Table-like output:
data = [
    ("Alice", 25, "Engineer"),
    ("Bob", 30, "Designer"),
    ("Charlie", 35, "Manager"),
]

print(f"\n{'Name':<12} {'Age':>5} {'Role':<12}")
print("-" * 30)
for name, age, role in data:
    print(f"{name:<12} {age:>5} {role:<12}")

# Printing with color (ANSI escape codes):
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RESET = "\033[0m"

print(f"{GREEN}Success!{RESET}")
print(f"{RED}Error!{RESET}")
print(f"{YELLOW}Warning!{RESET}")

# ------------------------------------------------------------
# 3.6 DEBUGGING WITH print()
# ------------------------------------------------------------
# print() is your #1 debugging tool.
# Here are patterns that help:

# Pattern: Print variable name and value
x = 42
print(f"{x = }")              # Output: x = 42 (Python 3.8+)
print(f"{x + 1 = }")          # Output: x + 1 = 43

# Pattern: Print with location info
def calculate(a, b):
    result = a + b
    print(f"[DEBUG] calculate({a}, {b}) = {result}")  # Debug line
    return result

calculate(3, 5)

# Pattern: Print type and value
value = "42"
print(f"Value: {value}, Type: {type(value).__name__}")

# ============================================================
# COMMON MISTAKES
# ============================================================

# MISTAKE 1: Forgetting input() returns a string
# age = input("Age: ")     # age is "25" (string), not 25 (int)
# print(age + 5)            # ERROR! Can't add string and int
# Fix: age = int(input("Age: "))

# MISTAKE 2: Missing space after prompt
# name = input("Name:")     # User types right after the colon
# Fix: name = input("Name: ")  # Space after colon

# MISTAKE 3: Not handling invalid input
# age = int(input("Age: "))  # Crashes if user types "abc"
# Fix: use try/except (covered in Topic 7)

# MISTAKE 4: Forgetting f-string prefix
# name = "Alice"
# print("Hello, {name}")     # Prints: Hello, {name} literally!
# print(f"Hello, {name}")    # Prints: Hello, Alice

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: Personal Info Card
# Create a program that stores your name, age, city, and hobby.
# Print a nicely formatted card with borders using f-strings.

# YOUR CODE HERE:


# EXERCISE 2: Simple Calculator (input-based)
# Ask the user for two numbers and an operation (+, -, *, /)
# Perform the operation and print the result.
# Handle division by zero.

# YOUR CODE HERE:


# EXERCISE 3: Receipt Generator
# Create a program that takes item names and prices,
# then prints a formatted receipt with totals.

# YOUR CODE HERE:


# ============================================================
# MINI PROJECT: Mad Libs Game
# ============================================================
# Build a Mad Libs game that:
# 1. Asks for a noun, verb, adjective, adverb, and place
# 2. Inserts them into a story template
# 3. Prints the funny story

# YOUR CODE HERE:


# SOLUTION:
print("=" * 40)
print("   MAD LIBS GAME")
print("=" * 40)

noun = input("Enter a noun: ")
verb = input("Enter a verb: ")
adjective = input("Enter an adjective: ")
adverb = input("Enter an adverb: ")
place = input("Enter a place: ")

story = f"""
One day, a {adjective} {noun} decided to {verb} {adverb}
at the {place}. Everyone was amazed! The {noun} had never
{verb}ed so {adverb} before. From that day on, the {adjective}
{noun} became famous at the {place}.
"""
print(story)
print("=" * 40)
