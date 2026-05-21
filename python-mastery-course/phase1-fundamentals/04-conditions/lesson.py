# ============================================================
# TOPIC 4: CONDITIONS (if, elif, else)
# ============================================================
# Conditions let your program make decisions.
# "If this is true, do that. Otherwise, do something else."
# Every decision in code comes down to True or False.
# ============================================================

# ------------------------------------------------------------
# 4.1 THE if STATEMENT
# ------------------------------------------------------------
# The simplest form: do something only if a condition is True.

age = 20

if age >= 18:
    print("You are an adult.")
    print("You can vote!")

# The indentation (4 spaces) is REQUIRED. It defines the block.
# Everything indented under "if" runs only when the condition is True.

# WRONG — no indentation:
# if age >= 18:
# print("This will cause an error!")

# WRONG — inconsistent indentation:
# if age >= 18:
#     print("This works")
#       print("This causes an error!")  # Different indent level

# ------------------------------------------------------------
# 4.2 if-else
# ------------------------------------------------------------
# "else" runs when the condition is False.

temperature = 30

if temperature > 25:
    print("It's hot outside!")
else:
    print("It's cool outside!")

# Only ONE branch runs — never both.

# ------------------------------------------------------------
# 4.3 if-elif-else
# ------------------------------------------------------------
# "elif" (else if) checks multiple conditions in order.
# Python checks from top to bottom and runs the FIRST True one.

score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Score: {score}, Grade: {grade}")
# Output: Score: 85, Grade: B

# IMPORTANT: The order matters!
# Python checks conditions top to bottom and STOPS at the first True.

x = 100
if x > 0:
    print("Positive")     # This runs
elif x > 50:
    print("Big positive")  # This is SKIPPED (already matched above)
elif x > 10:
    print("Very positive") # This is also SKIPPED

# You can have as many elif blocks as you want:
day = "Wednesday"

if day == "Monday":
    print("Start of work week")
elif day == "Tuesday":
    print("Second day")
elif day == "Wednesday":
    print("Midweek!")
elif day == "Thursday":
    print("Almost Friday")
elif day == "Friday":
    print("TGIF!")
elif day == "Saturday":
    print("Weekend!")
elif day == "Sunday":
    print("Rest day")
else:
    print("Invalid day")

# ------------------------------------------------------------
# 4.4 NESTED CONDITIONS
# ------------------------------------------------------------
# You can put if statements inside other if statements.

age = 25
has_license = True

if age >= 16:
    if has_license:
        print("You can drive!")
    else:
        print("You need to get a license first.")
else:
    print("You're too young to drive.")

# TIP: Avoid deep nesting (more than 2-3 levels).
# Instead, use early returns or combine conditions:

# Instead of this:
# if a:
#     if b:
#         if c:
#             do_something()

# Prefer this:
# if a and b and c:
#     do_something()

# ------------------------------------------------------------
# 4.5 CONDITIONAL EXPRESSIONS (Ternary Operator)
# ------------------------------------------------------------
# A one-line if-else for simple cases.

age = 20
status = "adult" if age >= 18 else "minor"
print(status)   # Output: adult

# Equivalent to:
# if age >= 18:
#     status = "adult"
# else:
#     status = "minor"

# More examples:
x = 10
result = "positive" if x > 0 else "negative" if x < 0 else "zero"
print(result)   # Output: positive

# Practical uses:
score = 85
passed = "Yes" if score >= 60 else "No"
print(f"Passed: {passed}")

# In f-strings:
temp = 30
print(f"Weather: {'Hot' if temp > 25 else 'Cool'}")

# ------------------------------------------------------------
# 4.6 COMPLEX CONDITIONS
# ------------------------------------------------------------
# Combining multiple conditions with and, or, not.

age = 25
income = 50000
credit_score = 720

# All conditions must be True (and):
if age >= 18 and income >= 30000 and credit_score >= 700:
    print("Loan approved!")

# At least one must be True (or):
is_student = True
is_senior = False
if is_student or is_senior:
    print("Discount available!")

# Negation (not):
is_banned = False
if not is_banned:
    print("Welcome!")

# Complex combination:
has_ticket = True
is_vip = False
age = 25

if has_ticket and (is_vip or age >= 18):
    print("Entry allowed")
# VIPs can enter regardless of age, but non-VIPs must be 18+

# ------------------------------------------------------------
# 4.7 match-case (Python 3.10+) — Pattern Matching
# ------------------------------------------------------------
# A cleaner alternative to many elif blocks.

command = "start"

match command:
    case "start":
        print("Starting system...")
    case "stop":
        print("Stopping system...")
    case "restart":
        print("Restarting system...")
    case "status":
        print("Checking status...")
    case _:                 # _ is the wildcard (like "else")
        print("Unknown command")

# Matching with multiple values:
day = "Saturday"
match day:
    case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
        print("Weekday")
    case "Saturday" | "Sunday":
        print("Weekend")

# ------------------------------------------------------------
# 4.8 PRACTICAL PATTERNS
# ------------------------------------------------------------

# Pattern 1: Input validation
def validate_age(age_str):
    if not age_str.isdigit():
        return False, "Must be a number"
    age = int(age_str)
    if age < 0:
        return False, "Age can't be negative"
    if age > 150:
        return False, "Age seems unrealistic"
    return True, "Valid"

valid, msg = validate_age("25")
print(f"Valid: {valid}, Message: {msg}")

# Pattern 2: Permission checking
def check_permission(user_role, action):
    permissions = {
        "admin": ["read", "write", "delete", "manage"],
        "editor": ["read", "write"],
        "viewer": ["read"]
    }
    if user_role not in permissions:
        return False
    return action in permissions[user_role]

print(check_permission("admin", "delete"))     # True
print(check_permission("viewer", "delete"))    # False

# Pattern 3: Status codes
def get_status_message(code):
    if code == 200:
        return "OK"
    elif code == 301:
        return "Moved Permanently"
    elif code == 404:
        return "Not Found"
    elif code == 500:
        return "Internal Server Error"
    else:
        return f"Unknown status: {code}"

print(get_status_message(404))  # Not Found

# ============================================================
# COMMON MISTAKES
# ============================================================

# MISTAKE 1: Using = instead of ==
# if x = 5:       # ERROR! = is assignment, not comparison
# if x == 5:      # Correct

# MISTAKE 2: Forgetting the colon
# if x > 5        # ERROR! Missing colon at end
# if x > 5:       # Correct

# MISTAKE 3: Inconsistent indentation
# if x > 5:
#     print("a")   # 4 spaces
#   print("b")     # ERROR! 2 spaces (inconsistent)

# MISTAKE 4: Using elif after else
# else:            # else must be last
#     print("end")
# elif x > 10:     # ERROR! Can't have elif after else

# MISTAKE 5: Not checking for empty strings/lists
# name = ""
# if name:          # False — empty string is falsy
#     print(name)
# else:
#     print("No name provided")

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: Number classifier
# Given a number, print if it's positive, negative, or zero.
# Also print if it's even or odd.

# YOUR CODE HERE:


# EXERCISE 2: Traffic light
# Given a color (red, yellow, green), print the appropriate action.
# Red: "Stop!", Yellow: "Caution!", Green: "Go!"

# YOUR CODE HERE:


# EXERCISE 3: Leap year checker
# A year is a leap year if:
# - Divisible by 4 AND not divisible by 100
# - OR divisible by 400
# Check if a given year is a leap year.

# YOUR CODE HERE:


# EXERCISE 4: Rock Paper Scissors
# Simulate one round of rock-paper-scissors.
# Get two players' choices and determine the winner.

# YOUR CODE HERE:


# ============================================================
# MINI PROJECT: Simple Calculator with Menu
# ============================================================
# Build a calculator that:
# 1. Shows a menu of operations (+, -, *, /, **, %)
# 2. Gets user's choice
# 3. Gets two numbers
# 4. Performs the operation
# 5. Handles errors (division by zero, invalid input)

# YOUR CODE HERE:


# SOLUTION:
print("=" * 30)
print("   SIMPLE CALCULATOR")
print("=" * 30)
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")
print("5. Power (**)")
print("6. Modulo (%)")
print("=" * 30)

choice = input("Select operation (1-6): ")
num1 = float(input("First number: "))
num2 = float(input("Second number: "))

if choice == "1":
    result = num1 + num2
    op = "+"
elif choice == "2":
    result = num1 - num2
    op = "-"
elif choice == "3":
    result = num1 * num2
    op = "*"
elif choice == "4":
    if num2 == 0:
        result = "Error: Division by zero!"
        op = "/"
    else:
        result = num1 / num2
        op = "/"
elif choice == "5":
    result = num1 ** num2
    op = "**"
elif choice == "6":
    if num2 == 0:
        result = "Error: Division by zero!"
        op = "%"
    else:
        result = num1 % num2
        op = "%"
else:
    result = "Invalid operation"
    op = "?"

if isinstance(result, str):
    print(f"\n{result}")
else:
    print(f"\n{num1} {op} {num2} = {result}")
