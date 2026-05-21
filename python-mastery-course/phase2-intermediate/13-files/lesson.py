# ============================================================
# TOPIC 13: FILE HANDLING
# ============================================================
# Almost every real program reads or writes files.
# Config files, data files, logs, reports — all need file I/O.
# ============================================================

# ------------------------------------------------------------
# 13.1 READING FILES
# ------------------------------------------------------------

# Basic file reading:
# with open("filename.txt", "r") as file:
#     content = file.read()

# The "with" statement automatically closes the file.

# Creating a sample file to work with:
with open("sample.txt", "w") as f:
    f.write("Hello, World!\n")
    f.write("This is line 2.\n")
    f.write("This is line 3.\n")
    f.write("Goodbye!\n")

# Read entire file:
with open("sample.txt", "r") as f:
    content = f.read()
    print(content)

# Read line by line:
with open("sample.txt", "r") as f:
    for line in f:
        print(f"Line: {line.strip()}")  # .strip() removes \n

# Read all lines into a list:
with open("sample.txt", "r") as f:
    lines = f.readlines()
    print(lines)  # ['Hello, World!\n', 'This is line 2.\n', ...]

# Read single line:
with open("sample.txt", "r") as f:
    first_line = f.readline()
    print(f"First: {first_line.strip()}")

# ------------------------------------------------------------
# 13.2 WRITING FILES
# ------------------------------------------------------------

# Write mode ("w") — creates file or OVERWRITES existing:
with open("output.txt", "w") as f:
    f.write("First line\n")
    f.write("Second line\n")

# Write multiple lines:
lines = ["Line 1\n", "Line 2\n", "Line 3\n"]
with open("output.txt", "w") as f:
    f.writelines(lines)

# ------------------------------------------------------------
# 13.3 APPEND MODE
# ------------------------------------------------------------
# Append mode ("a") adds to the END of existing file:

with open("log.txt", "a") as f:
    f.write(f"Log entry at {__import__('datetime').datetime.now()}\n")

# ------------------------------------------------------------
# 13.4 BINARY FILES
# ------------------------------------------------------------
# "rb" for reading binary, "wb" for writing binary.
# Used for images, audio, compiled code, etc.

# Write binary:
data = bytes([65, 66, 67, 68, 69])  # ASCII codes for ABCDE
with open("binary.dat", "wb") as f:
    f.write(data)

# Read binary:
with open("binary.dat", "rb") as f:
    content = f.read()
    print(content)           # b'ABCDE'
    print(list(content))     # [65, 66, 67, 68, 69]

# ------------------------------------------------------------
# 13.5 WORKING WITH JSON FILES
# ------------------------------------------------------------
import json

# Writing JSON:
data = {
    "name": "Alice",
    "age": 25,
    "skills": ["Python", "JavaScript", "SQL"],
    "address": {
        "city": "New York",
        "country": "USA"
    }
}

with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

# Reading JSON:
with open("data.json", "r") as f:
    loaded = json.load(f)
    print(loaded["name"])
    print(loaded["skills"])

# JSON string operations:
json_string = json.dumps(data, indent=2)    # Dict to string
parsed = json.loads(json_string)            # String to dict

# ------------------------------------------------------------
# 13.6 WORKING WITH CSV FILES
# ------------------------------------------------------------
import csv

# Writing CSV:
users = [
    ["Name", "Age", "City"],
    ["Alice", 25, "New York"],
    ["Bob", 30, "San Francisco"],
    ["Charlie", 35, "Chicago"]
]

with open("users.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(users)

# Reading CSV:
with open("users.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# CSV with dictionaries:
with open("users_dict.csv", "w", newline="") as f:
    fieldnames = ["Name", "Age", "City"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerow({"Name": "Alice", "Age": 25, "City": "New York"})
    writer.writerow({"Name": "Bob", "Age": 30, "City": "San Francisco"})

with open("users_dict.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(dict(row))

# ------------------------------------------------------------
# 13.7 FILE POSITION
# ------------------------------------------------------------
with open("sample.txt", "r") as f:
    print(f.tell())        # 0 (current position)
    f.read(5)              # Read 5 characters
    print(f.tell())        # 5
    f.seek(0)              # Go back to beginning
    print(f.tell())        # 0
    print(f.read(5))       # Hello

# ------------------------------------------------------------
# 13.8 ERROR HANDLING WITH FILES
# ------------------------------------------------------------
def safe_read(filename):
    try:
        with open(filename, "r") as f:
            return f.read()
    except FileNotFoundError:
        print(f"File not found: {filename}")
        return None
    except PermissionError:
        print(f"Permission denied: {filename}")
        return None
    except Exception as e:
        print(f"Error reading {filename}: {e}")
        return None

content = safe_read("nonexistent.txt")

# ------------------------------------------------------------
# 13.9 PRACTICAL FILE PATTERNS
# ------------------------------------------------------------

# Pattern 1: Configuration file
import json

CONFIG_FILE = "config.json"

def load_config():
    try:
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"debug": False, "max_retries": 3}

def save_config(config):
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)

# Pattern 2: Log file with rotation
from datetime import datetime

def log_message(message, filename="app.log"):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(filename, "a") as f:
        f.write(f"[{timestamp}] {message}\n")

# Pattern 3: Temporary file processing
import tempfile
import os

with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".txt") as f:
    f.write("Temporary data")
    temp_path = f.name

# Process the temp file
with open(temp_path, "r") as f:
    print(f.read())

os.unlink(temp_path)  # Delete temp file

# Pattern 4: Context manager for file locking
class FileLock:
    def __init__(self, filename):
        self.filename = filename
        self.lock_file = filename + ".lock"

    def __enter__(self):
        # Create lock file
        while os.path.exists(self.lock_file):
            import time
            time.sleep(0.1)
        with open(self.lock_file, "w") as f:
            f.write(str(os.getpid()))
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        # Remove lock file
        if os.path.exists(self.lock_file):
            os.unlink(self.lock_file)
        return False

# Usage:
# with FileLock("data.txt"):
#     # Only one process can be here at a time
#     process_file("data.txt")

# ============================================================
# COMMON MISTAKES
# ============================================================

# MISTAKE 1: Not using "with" statement
# f = open("file.txt")
# data = f.read()
# # Forgot f.close()! File stays open.
# Fix: Always use "with open(...) as f:"

# MISTAKE 2: Forgetting newline="" for CSV
# with open("file.csv", "w") as f:  # Extra blank lines on Windows!
# Fix: with open("file.csv", "w", newline="") as f:

# MISTAKE 3: Not handling encoding
# open("file.txt")  # Uses system default encoding
# Fix: open("file.txt", encoding="utf-8")

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: Word counter
# Read a text file and count word frequencies.
# Output the top 10 most common words.

# YOUR CODE HERE:


# EXERCISE 2: CSV processor
# Read a CSV file of sales data.
# Calculate total sales, average, and best month.

# YOUR CODE HERE:


# EXERCISE 3: Config manager
# Build a config system that:
# - Loads from JSON file
# - Has defaults for missing keys
# - Validates required fields
# - Saves back to file

# YOUR CODE HERE:


# ============================================================
# MINI PROJECT: File-Based Database
# ============================================================
# Build a simple file-based database:
# 1. Stores records as JSON
# 2. CRUD operations (Create, Read, Update, Delete)
# 3. Search/filter functionality
# 4. Auto-save to file
# 5. Data validation

# YOUR CODE HERE:


# SOLUTION:
import json
from datetime import datetime

class FileDB:
    def __init__(self, filename):
        self.filename = filename
        self.data = self._load()

    def _load(self):
        try:
            with open(self.filename, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return {}

    def _save(self):
        with open(self.filename, "w") as f:
            json.dump(self.data, f, indent=2)

    def create(self, collection, record):
        if collection not in self.data:
            self.data[collection] = []

        if "id" not in record:
            record["id"] = len(self.data[collection]) + 1
        record["created_at"] = datetime.now().isoformat()

        self.data[collection].append(record)
        self._save()
        return record

    def read(self, collection, record_id=None):
        if collection not in self.data:
            return []

        if record_id is None:
            return self.data[collection]

        for record in self.data[collection]:
            if record["id"] == record_id:
                return record
        return None

    def update(self, collection, record_id, updates):
        if collection not in self.data:
            return False

        for record in self.data[collection]:
            if record["id"] == record_id:
                record.update(updates)
                record["updated_at"] = datetime.now().isoformat()
                self._save()
                return True
        return False

    def delete(self, collection, record_id):
        if collection not in self.data:
            return False

        for i, record in enumerate(self.data[collection]):
            if record["id"] == record_id:
                self.data[collection].pop(i)
                self._save()
                return True
        return False

    def search(self, collection, **criteria):
        if collection not in self.data:
            return []

        results = []
        for record in self.data[collection]:
            if all(record.get(k) == v for k, v in criteria.items()):
                results.append(record)
        return results

# Usage:
db = FileDB("mydb.json")

# Create
db.create("users", {"name": "Alice", "age": 25, "role": "admin"})
db.create("users", {"name": "Bob", "age": 30, "role": "user"})
db.create("users", {"name": "Charlie", "age": 35, "role": "user"})

# Read
print("All users:", db.read("users"))
print("User 1:", db.read("users", 1))

# Update
db.update("users", 1, {"age": 26})

# Delete
db.delete("users", 3)

# Search
admins = db.search("users", role="admin")
print("Admins:", admins)

# Cleanup
import os
os.remove("mydb.json")
