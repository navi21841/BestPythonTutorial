# ============================================================
# TOPIC 11: STRINGS DEEP DIVE
# ============================================================
# Strings are sequences of characters. They are immutable
# (cannot be changed in place). Every string operation
# creates a NEW string.
# ============================================================

# ------------------------------------------------------------
# 11.1 STRING BASICS
# ------------------------------------------------------------

# Creating strings:
single = 'Hello'
double = "Hello"
triple = """Multi
line
string"""

# Escape sequences:
print("Line1\nLine2")         # Newline
print("Tab\there")            # Tab
print("Backslash: \\")        # Backslash
print("Quote: \"")            # Double quote
print("Single: \'")           # Single quote
print("Unicode: \u0041")      # Unicode (A)

# Raw strings (no escape processing):
path = r"C:\Users\new\folder"
print(path)                   # C:\Users\new\folder

# ------------------------------------------------------------
# 11.2 STRING INDEXING AND SLICING
# ------------------------------------------------------------
# Same as lists — strings are sequences.

text = "Hello, World!"
print(text[0])        # H
print(text[-1])       # !
print(text[0:5])      # Hello
print(text[7:])       # World!
print(text[::-1])     # !dlroW ,olleH (reversed)

# Strings are IMMUTABLE:
# text[0] = "h"       # TypeError! Can't modify.

# ------------------------------------------------------------
# 11.3 STRING METHODS — Case Conversion
# ------------------------------------------------------------
text = "Hello, World!"

print(text.upper())           # HELLO, WORLD!
print(text.lower())           # hello, world!
print(text.title())           # Hello, World!
print(text.capitalize())      # Hello, world! (first char only)
print(text.swapcase())        # hELLO, wORLD!

# ------------------------------------------------------------
# 11.4 STRING METHODS — Searching
# ------------------------------------------------------------
text = "Hello, World!"

print(text.startswith("Hello"))   # True
print(text.endswith("World!"))    # True
print(text.find("World"))         # 7 (index where found)
print(text.find("xyz"))           # -1 (not found)
print(text.index("World"))        # 7 (like find, but raises error if not found)
print(text.count("l"))            # 3

# ------------------------------------------------------------
# 11.5 STRING METHODS — Modifying
# ------------------------------------------------------------
text = "  Hello, World!  "

print(text.strip())           # "Hello, World!" (removes both ends)
print(text.lstrip())          # "Hello, World!  " (left only)
print(text.rstrip())          # "  Hello, World!" (right only)

text = "Hello, World!"
print(text.replace("World", "Python"))  # Hello, Python!
print(text.replace("l", "L", 2))        # HeLLo, World! (replace first 2)

# Split and join:
text = "apple,banana,cherry"
fruits = text.split(",")
print(fruits)                 # ['apple', 'banana', 'cherry']

words = ["Hello", "World"]
sentence = " ".join(words)
print(sentence)               # Hello World

csv = ",".join(words)
print(csv)                    # Hello,World

# ------------------------------------------------------------
# 11.6 STRING METHODS — Validation
# ------------------------------------------------------------
print("hello".isalpha())      # True (all letters)
print("hello123".isalnum())   # True (letters and numbers)
print("12345".isdigit())      # True (all digits)
print("  ".isspace())         # True (all whitespace)
print("Hello".isupper())      # False
print("HELLO".isupper())      # True
print("hello".islower())      # True
print("Hello World".istitle()) # True

# Practical validation:
def is_valid_username(username):
    if not username:
        return False, "Username cannot be empty"
    if len(username) < 3:
        return False, "Username must be at least 3 characters"
    if len(username) > 20:
        return False, "Username must be at most 20 characters"
    if not username[0].isalpha():
        return False, "Username must start with a letter"
    if not all(c.isalnum() or c == '_' for c in username):
        return False, "Username can only contain letters, numbers, and underscores"
    return True, "Valid"

print(is_valid_username("alice_123"))  # (True, 'Valid')
print(is_valid_username("123abc"))     # (False, 'Username must start with a letter')

# ------------------------------------------------------------
# 11.7 F-STRINGS ADVANCED
# ------------------------------------------------------------
name = "Alice"
age = 25
pi = 3.14159

# Format specifiers:
print(f"{pi:.2f}")            # 3.14 (2 decimal places)
print(f"{pi:.4f}")            # 3.1416
print(f"{1000000:,}")         # 1,000,000
print(f"{1000000:_}")         # 1_000_000
print(f"{0.856:.1%}")         # 85.6%
print(f"{42:05d}")            # 00042
print(f"{255:#x}")            # 0xff (hex)
print(f"{255:#o}")            # 0o377 (octal)
print(f"{255:#b}")            # 0b11111111 (binary)

# Alignment:
print(f"{'left':<20}|")       # Left-align, width 20
print(f"{'right':>20}|")      # Right-align, width 20
print(f"{'center':^20}|")     # Center, width 20
print(f"{'fill':*^20}|")      # Center with fill character

# Expressions inside f-strings:
print(f"{2 + 2 = }")          # 2 + 2 = 4 (Python 3.8+)
print(f"{'hello'.upper()}")   # HELLO
print(f"{[1,2,3]}")           # [1, 2, 3]

# Nested f-strings:
width = 10
precision = 3
value = 3.14159
print(f"{value:{width}.{precision}}")  #      3.14

# ------------------------------------------------------------
# 11.8 STRING TEMPLATES
# ------------------------------------------------------------
from string import Template

t = Template("Hello, $name! You are $age years old.")
result = t.substitute(name="Alice", age=25)
print(result)

# safe_substitute won't crash on missing keys:
result = t.safe_substitute(name="Alice")
print(result)  # Hello, Alice! You are $age years old.

# ------------------------------------------------------------
# 11.9 PRACTICAL STRING PATTERNS
# ------------------------------------------------------------

# Pattern 1: Clean and normalize user input
def clean_input(text):
    return text.strip().lower().replace("  ", " ")

print(clean_input("  Hello   World  "))  # hello world

# Pattern 2: Extract data from strings
def extract_email_parts(email):
    local, domain = email.split("@")
    return {"local": local, "domain": domain}

print(extract_email_parts("user@example.com"))

# Pattern 3: Mask sensitive data
def mask_card(card_number):
    return "*" * (len(card_number) - 4) + card_number[-4:]

print(mask_card("4111111111111111"))  # ************1111

# Pattern 4: Truncate with ellipsis
def truncate(text, max_len=50):
    if len(text) <= max_len:
        return text
    return text[:max_len - 3] + "..."

long_text = "This is a very long string that needs to be truncated for display"
print(truncate(long_text, 30))

# Pattern 5: String to slug (URL-friendly)
def to_slug(text):
    return text.lower().strip().replace(" ", "-").replace("_", "-")

print(to_slug("Hello World Post!"))  # hello-world-post!

# ============================================================
# COMMON MISTAKES
# ============================================================

# MISTAKE 1: Strings are immutable
# s = "hello"
# s[0] = "H"         # TypeError!
# Fix: s = "H" + s[1:]

# MISTAKE 2: Using == instead of in for substring check
# if "hello" in "hello world":  # Correct

# MISTAKE 3: Not stripping input
# user_input = input("Name: ")   # May have extra spaces
# Fix: user_input = input("Name: ").strip()

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: String analyzer
# Write a function that analyzes a string and returns:
# - Character count (with and without spaces)
# - Word count
# - Sentence count
# - Most common character
# - Vowel/consonant count

# YOUR CODE HERE:


# EXERCISE 2: Caesar cipher
# Implement a Caesar cipher that shifts each letter by N positions.

# YOUR CODE HERE:


# EXERCISE 3: Template engine
# Build a simple template engine that replaces {{variable}} placeholders.

# YOUR CODE HERE:


# ============================================================
# MINI PROJECT: Text Processor
# ============================================================
# Build a text processor that:
# 1. Reads text input
# 2. Counts words, sentences, paragraphs
# 3. Finds most common words
# 4. Extracts emails, URLs, phone numbers
# 5. Generates a summary report

# YOUR CODE HERE:


# SOLUTION:
import re
from collections import Counter

def analyze_text(text):
    # Basic counts
    chars_with_spaces = len(text)
    chars_no_spaces = len(text.replace(" ", "").replace("\n", ""))
    words = text.split()
    word_count = len(words)
    sentences = len(re.split(r'[.!?]+', text)) - 1
    paragraphs = len([p for p in text.split("\n\n") if p.strip()])

    # Word frequency
    clean_words = [w.lower().strip(".,!?;:'\"()") for w in words]
    word_freq = Counter(clean_words)

    # Extract patterns
    emails = re.findall(r'[\w.+-]+@[\w-]+\.[\w.-]+', text)
    urls = re.findall(r'https?://[\w./-]+', text)
    phones = re.findall(r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}', text)

    return {
        "chars_with_spaces": chars_with_spaces,
        "chars_no_spaces": chars_no_spaces,
        "words": word_count,
        "sentences": sentences,
        "paragraphs": paragraphs,
        "most_common_words": word_freq.most_common(5),
        "emails": emails,
        "urls": urls,
        "phones": phones,
    }

sample = """Hello World. This is a test email: user@example.com.
Visit https://example.com for more info. Call (555) 123-4567.

This is a second paragraph with more text. The quick brown fox
jumps over the lazy dog. Contact info@test.org for support."""

result = analyze_text(sample)
for key, value in result.items():
    print(f"{key}: {value}")
