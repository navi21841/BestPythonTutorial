# ============================================================
# TOPIC 5: LOOPS
# ============================================================
# Loops repeat code multiple times.
# Instead of writing the same thing over and over,
# you write it once and let the loop repeat it.
# ============================================================

# ------------------------------------------------------------
# 5.1 THE for LOOP
# ------------------------------------------------------------
# A for loop iterates over a sequence (list, string, range, etc.)
# "For each item in this collection, do something."

# Iterating over a list:
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"I like {fruit}")
# Output:
# I like apple
# I like banana
# I like cherry

# Iterating over a string:
for letter in "Python":
    print(letter, end=" ")
# Output: P y t h o n

# Iterating over a range of numbers:
# range(stop) — from 0 to stop-1
for i in range(5):
    print(i, end=" ")
# Output: 0 1 2 3 4

# range(start, stop) — from start to stop-1
for i in range(1, 6):
    print(i, end=" ")
# Output: 1 2 3 4 5

# range(start, stop, step) — with a step
for i in range(0, 10, 2):
    print(i, end=" ")
# Output: 0 2 4 6 8

# Counting backwards:
for i in range(5, 0, -1):
    print(i, end=" ")
# Output: 5 4 3 2 1

# ------------------------------------------------------------
# 5.2 THE while LOOP
# ------------------------------------------------------------
# A while loop repeats as long as a condition is True.
# "While this is true, keep doing this."

count = 0
while count < 5:
    print(count, end=" ")
    count += 1    # IMPORTANT: Update the variable or you get an infinite loop!
# Output: 0 1 2 3 4

# WARNING: Infinite loop! (Don't run this)
# while True:
#     print("This never stops!")

# Safe while True with break:
# while True:
#     command = input("Enter command (quit to exit): ")
#     if command == "quit":
#         break
#     print(f"You said: {command}")

# ------------------------------------------------------------
# 5.3 break — Exit the Loop Early
# ------------------------------------------------------------
# break immediately stops the loop and continues after it.

for i in range(10):
    if i == 5:
        break              # Stop when i reaches 5
    print(i, end=" ")
# Output: 0 1 2 3 4

# Practical use: Search with early exit:
names = ["Alice", "Bob", "Charlie", "Diana"]
search = "Charlie"
found = False

for name in names:
    if name == search:
        found = True
        break              # No need to keep searching
    print(f"Checked {name}")

print(f"Found: {found}")

# ------------------------------------------------------------
# 5.4 continue — Skip to Next Iteration
# ------------------------------------------------------------
# continue skips the rest of the current iteration
# and moves to the next one.

for i in range(10):
    if i % 2 == 0:
        continue           # Skip even numbers
    print(i, end=" ")
# Output: 1 3 5 7 9

# Another example: Skip invalid data
scores = [85, -1, 92, 78, -5, 88, 100]
valid_scores = []

for score in scores:
    if score < 0:
        print(f"Skipping invalid score: {score}")
        continue           # Skip negative scores
    valid_scores.append(score)

print(f"Valid scores: {valid_scores}")

# ------------------------------------------------------------
# 5.5 for-else and while-else
# ------------------------------------------------------------
# Python has a unique feature: else on loops.
# The else block runs ONLY if the loop completed normally
# (without hitting break).

# Search for a number:
numbers = [1, 3, 5, 7, 9]
target = 6

for num in numbers:
    if num == target:
        print(f"Found {target}!")
        break
else:
    # This runs only if the for loop didn't break
    print(f"{target} not found in the list")

# Output: 6 not found in the list

# With while:
x = 0
while x < 5:
    if x == 10:
        break
    x += 1
else:
    print("Loop completed without break")
# Output: Loop completed without break

# ------------------------------------------------------------
# 5.6 NESTED LOOPS
# ------------------------------------------------------------
# A loop inside another loop.
# The inner loop completes all its iterations for each
# iteration of the outer loop.

# Multiplication table:
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i*j}", end="  |  ")
    print()  # New line after each row
# Output:
# 1 x 1 = 1  |  1 x 2 = 2  |  1 x 3 = 3  |
# 2 x 1 = 2  |  2 x 2 = 4  |  2 x 3 = 6  |
# 3 x 1 = 3  |  3 x 2 = 6  |  3 x 3 = 9  |

# Star pattern:
for i in range(5):
    for j in range(i + 1):
        print("*", end="")
    print()
# Output:
# *
# **
# ***
# ****
# *****

# ------------------------------------------------------------
# 5.7 enumerate() — Getting Index and Value
# ------------------------------------------------------------
# enumerate() gives you both the index and the value.

fruits = ["apple", "banana", "cherry"]

# Without enumerate (the old way):
for i in range(len(fruits)):
    print(f"{i}: {fruits[i]}")

# With enumerate (the Pythonic way):
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Start counting from a different number:
for index, fruit in enumerate(fruits, start=1):
    print(f"{index}. {fruit}")

# ------------------------------------------------------------
# 5.8 zip() — Iterating Over Multiple Sequences
# ------------------------------------------------------------
# zip() pairs up elements from multiple sequences.

names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]

for name, score in zip(names, scores):
    print(f"{name}: {score}")
# Output:
# Alice: 85
# Bob: 92
# Charlie: 78

# zip stops at the shortest sequence:
a = [1, 2, 3, 4, 5]
b = ["a", "b", "c"]
for x, y in zip(a, b):
    print(f"{x}-{y}", end=" ")
# Output: 1-a 2-b 3-c

# ------------------------------------------------------------
# 5.9 LIST COMPREENSIONS — Compact Loop Expressions
# ------------------------------------------------------------
# A concise way to create lists from loops.
# [expression for item in sequence if condition]

# Traditional way:
squares = []
for x in range(5):
    squares.append(x ** 2)
print(squares)  # [0, 1, 4, 9, 16]

# List comprehension:
squares = [x ** 2 for x in range(5)]
print(squares)  # [0, 1, 4, 9, 16]

# With condition (filter):
evens = [x for x in range(10) if x % 2 == 0]
print(evens)    # [0, 2, 4, 6, 8]

# With transformation:
names = ["alice", "BOB", "Charlie"]
capitalized = [name.title() for name in names]
print(capitalized)  # ['Alice', 'Bob', 'Charlie']

# Nested comprehension (2D):
matrix = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(matrix)  # [[1, 2, 3], [2, 4, 6], [3, 6, 9]]

# ------------------------------------------------------------
# 5.10 DICTIONARY COMPREENSIONS
# ------------------------------------------------------------
# {key: value for item in sequence}

# Create a dict from two lists:
names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]
score_dict = {name: score for name, score in zip(names, scores)}
print(score_dict)  # {'Alice': 85, 'Bob': 92, 'Charlie': 78}

# With condition:
passed = {name: score for name, score in score_dict.items() if score >= 80}
print(passed)  # {'Alice': 85, 'Bob': 92}

# ------------------------------------------------------------
# 5.11 SET COMPREENSIONS
# ------------------------------------------------------------
# Same as list comprehension but creates a set (unique values).

numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique_squares = {x ** 2 for x in numbers}
print(unique_squares)  # {16, 1, 4, 9}

# ------------------------------------------------------------
# 5.12 PRACTICAL LOOP PATTERNS
# ------------------------------------------------------------

# Pattern 1: Accumulator
total = 0
for i in range(1, 101):
    total += i
print(f"Sum 1-100: {total}")  # 5050

# Pattern 2: Finding minimum/maximum
numbers = [34, 12, 56, 7, 89, 23]
minimum = numbers[0]
for num in numbers[1:]:
    if num < minimum:
        minimum = num
print(f"Min: {minimum}")  # 7

# Pattern 3: Counting
text = "hello world"
vowels = 0
for char in text:
    if char in "aeiou":
        vowels += 1
print(f"Vowels: {vowels}")  # 3

# Pattern 4: Building a string
result = ""
for i in range(5):
    result += str(i) + "-"
print(result.rstrip("-"))  # 0-1-2-3-4

# Pattern 5: Filtering
data = [1, -2, 3, -4, 5, -6]
positive = []
for x in data:
    if x > 0:
        positive.append(x)
print(f"Positive: {positive}")  # [1, 3, 5]

# ============================================================
# COMMON MISTAKES
# ============================================================

# MISTAKE 1: Infinite loop
# count = 0
# while count < 5:
#     print(count)
#     # Forgot count += 1 — loop never ends!

# MISTAKE 2: Off-by-one error
# for i in range(5):     # 0,1,2,3,4 (5 numbers, but starts at 0)
# for i in range(1, 5):  # 1,2,3,4 (4 numbers, not 5!)

# MISTAKE 3: Modifying list while iterating
# WRONG:
# items = [1, 2, 3, 4, 5]
# for item in items:
#     if item % 2 == 0:
#         items.remove(item)  # DON'T modify a list while iterating!

# RIGHT:
# items = [1, 2, 3, 4, 5]
# items = [item for item in items if item % 2 != 0]

# MISTAKE 4: Using range(len()) instead of enumerate
# for i in range(len(fruits)):
#     print(i, fruits[i])         # Works but not Pythonic
# for i, fruit in enumerate(fruits):
#     print(i, fruit)             # Better!

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: Count to N
# Print numbers from 1 to N (user input).
# Skip numbers divisible by 3.

# YOUR CODE HERE:


# EXERCISE 2: Factorial
# Calculate the factorial of a number.
# factorial(5) = 5 * 4 * 3 * 2 * 1 = 120

# YOUR CODE HERE:


# EXERCISE 3: FizzBuzz
# Print numbers 1 to 100, but:
# - For multiples of 3, print "Fizz"
# - For multiples of 5, print "Buzz"
# - For multiples of both, print "FizzBuzz"
# - Otherwise, print the number

# YOUR CODE HERE:


# EXERCISE 4: Pattern printer
# Print this pattern:
# *
# **
# ***
# ****
# *****
# ****
# ***
# **
# *

# YOUR CODE HERE:


# ============================================================
# MINI PROJECT: Number Guessing Game
# ============================================================
# Build a guessing game that:
# 1. Generates a random number between 1 and 100
# 2. Lets the user guess until they get it right
# 3. Tells them if their guess is too high or too low
# 4. Counts the number of attempts
# 5. Asks if they want to play again

# YOUR CODE HERE:


# SOLUTION:
import random

while True:
    secret = random.randint(1, 100)
    attempts = 0
    print("\nI'm thinking of a number between 1 and 100!")

    while True:
        guess = int(input("Your guess: "))
        attempts += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"Correct! You got it in {attempts} attempts!")
            break

    play_again = input("Play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thanks for playing!")
        break
