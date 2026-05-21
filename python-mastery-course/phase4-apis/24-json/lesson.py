# ============================================================
# TOPIC 24: JSON HANDLING
# ============================================================
# JSON (JavaScript Object Notation) is the universal data format
# for APIs and configuration. Python's json module handles it.
# ============================================================

import json
from datetime import datetime
from pathlib import Path

# ------------------------------------------------------------
# 24.1 JSON BASICS
# ------------------------------------------------------------

# Python dict to JSON string:
data = {
    "name": "Alice",
    "age": 25,
    "skills": ["Python", "JavaScript"],
    "address": {
        "city": "New York",
        "country": "USA"
    },
    "is_active": True,
    "balance": 1234.56
}

# dumps = dict to string:
json_string = json.dumps(data)
print(json_string)

# Pretty print:
json_pretty = json.dumps(data, indent=2)
print(json_pretty)

# JSON string to Python dict:
parsed = json.loads(json_string)
print(parsed["name"])
print(parsed["skills"])

# ------------------------------------------------------------
# 24.2 FILE OPERATIONS
# ------------------------------------------------------------

# Write JSON to file:
with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

# Read JSON from file:
with open("data.json", "r") as f:
    loaded = json.load(f)
    print(loaded["name"])

# ------------------------------------------------------------
# 24.3 HANDLING SPECIAL TYPES
# ------------------------------------------------------------

# JSON doesn't support: datetime, sets, custom objects
# You need custom encoders/decoders:

class DateTimeEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.isoformat()
        return super().default(obj)

data_with_date = {
    "name": "Alice",
    "created_at": datetime.now()
}

json_str = json.dumps(data_with_date, cls=DateTimeEncoder, indent=2)
print(json_str)

# Custom decoder:
def datetime_decoder(dct):
    for key, value in dct.items():
        if isinstance(value, str):
            try:
                dct[key] = datetime.fromisoformat(value)
            except ValueError:
                pass
    return dct

parsed = json.loads(json_str, object_hook=datetime_decoder)
print(parsed["created_at"])

# ------------------------------------------------------------
# 24.4 WORKING WITH API RESPONSES
# ------------------------------------------------------------

# Typical API response:
api_response = '''
{
    "status": "success",
    "data": {
        "users": [
            {"id": 1, "name": "Alice", "email": "alice@example.com"},
            {"id": 2, "name": "Bob", "email": "bob@example.com"}
        ],
        "total": 2,
        "page": 1
    },
    "errors": []
}
'''

response = json.loads(api_response)

# Navigate nested data:
users = response["data"]["users"]
for user in users:
    print(f"{user['name']}: {user['email']}")

# ------------------------------------------------------------
# 24.5 JSON VALIDATION
# ------------------------------------------------------------

def validate_json(json_string):
    """Validate if a string is valid JSON."""
    try:
        json.loads(json_string)
        return True, "Valid JSON"
    except json.JSONDecodeError as e:
        return False, f"Invalid JSON: {e}"

# Test:
valid, msg = validate_json('{"name": "Alice"}')
print(f"Valid: {valid}, {msg}")

valid, msg = validate_json('{invalid json}')
print(f"Valid: {valid}, {msg}")

# ------------------------------------------------------------
# 24.6 JSON PATH OPERATIONS
# ------------------------------------------------------------

def get_nested_value(data, path, default=None):
    """Get a value from nested dict using dot notation."""
    keys = path.split(".")
    current = data

    for key in keys:
        if isinstance(current, dict) and key in current:
            current = current[key]
        else:
            return default

    return current

# Example:
data = {
    "user": {
        "profile": {
            "name": "Alice",
            "settings": {
                "theme": "dark"
            }
        }
    }
}

print(get_nested_value(data, "user.profile.name"))           # Alice
print(get_nested_value(data, "user.profile.settings.theme")) # dark
print(get_nested_value(data, "user.email", "N/A"))           # N/A

# ------------------------------------------------------------
# 24.7 JSON SCHEMA VALIDATION
# ------------------------------------------------------------

# Install: pip install jsonschema
try:
    from jsonschema import validate, ValidationError

    schema = {
        "type": "object",
        "properties": {
            "name": {"type": "string"},
            "age": {"type": "integer", "minimum": 0},
            "email": {"type": "string", "format": "email"},
        },
        "required": ["name", "age"],
    }

    # Valid data:
    valid_data = {"name": "Alice", "age": 25, "email": "alice@example.com"}
    validate(instance=valid_data, schema=schema)
    print("Valid!")

    # Invalid data:
    invalid_data = {"name": "Alice", "age": -5}
    try:
        validate(instance=invalid_data, schema=schema)
    except ValidationError as e:
        print(f"Invalid: {e.message}")

except ImportError:
    print("jsonschema not installed")

# ------------------------------------------------------------
# 24.8 PRACTICAL PATTERNS
# ------------------------------------------------------------

# Pattern 1: Config file
CONFIG_FILE = "config.json"

DEFAULT_CONFIG = {
    "app_name": "MyApp",
    "version": "1.0.0",
    "debug": False,
    "database": {
        "host": "localhost",
        "port": 5432,
        "name": "mydb"
    }
}

def load_config():
    try:
        with open(CONFIG_FILE) as f:
            config = json.load(f)
        # Merge with defaults for missing keys:
        return {**DEFAULT_CONFIG, **config}
    except FileNotFoundError:
        return DEFAULT_CONFIG

def save_config(config):
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)

# Pattern 2: JSON Lines format (one JSON object per line)
def write_jsonl(data, filename):
    with open(filename, "w") as f:
        for item in data:
            f.write(json.dumps(item) + "\n")

def read_jsonl(filename):
    data = []
    with open(filename) as f:
        for line in f:
            data.append(json.loads(line.strip()))
    return data

# ============================================================
# CLEANUP
# ============================================================
if Path("data.json").exists():
    Path("data.json").unlink()
if Path("config.json").exists():
    Path("config.json").unlink()
