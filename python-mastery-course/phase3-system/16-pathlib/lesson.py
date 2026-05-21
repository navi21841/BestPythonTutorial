# ============================================================
# TOPIC 16: PATHLIB — Modern File Handling
# ============================================================
# pathlib is the modern way to handle file paths in Python.
# It uses object-oriented paths instead of string manipulation.
# Available since Python 3.4, recommended for all new code.
# ============================================================

from pathlib import Path

# ------------------------------------------------------------
# 16.1 CREATING PATHS
# ------------------------------------------------------------

# Current directory:
cwd = Path.cwd()
print(f"Current directory: {cwd}")

# Home directory:
home = Path.home()
print(f"Home directory: {home}")

# From string:
p = Path("folder/subfolder/file.txt")
print(f"Path: {p}")

# Absolute path:
abs_path = Path("folder/file.txt").resolve()
print(f"Absolute: {abs_path}")

# From parts:
p = Path("folder") / "subfolder" / "file.txt"
print(f"Joined: {p}")

# ------------------------------------------------------------
# 16.2 PATH PROPERTIES
# ------------------------------------------------------------
p = Path("/home/user/documents/report.pdf")

print(f"Name: {p.name}")          # report.pdf
print(f"Stem: {p.stem}")          # report
print(f"Suffix: {p.suffix}")      # .pdf
print(f"Parent: {p.parent}")      # /home/user/documents
print(f"Parts: {p.parts}")        # ('/', 'home', 'user', 'documents', 'report.pdf')

# ------------------------------------------------------------
# 16.3 CHECKING PATHS
# ------------------------------------------------------------
p = Path("lesson.py")

print(f"Exists: {p.exists()}")
print(f"Is file: {p.is_file()}")
print(f"Is dir: {p.is_dir()}")
print(f"Is absolute: {p.is_absolute()}")

# ------------------------------------------------------------
# 16.4 READING AND WRITING FILES
# ------------------------------------------------------------
p = Path("test_file.txt")

# Write text:
p.write_text("Hello, World!\nLine 2\n")

# Read text:
content = p.read_text()
print(f"Content: {content}")

# Write bytes:
p.with_suffix(".bin").write_bytes(b"binary data")

# Read bytes:
data = p.with_suffix(".bin").read_bytes()
print(f"Bytes: {data}")

# ------------------------------------------------------------
# 16.5 LISTING DIRECTORIES
# ------------------------------------------------------------

# List all items:
cwd = Path.cwd()
print("\nFiles in current directory:")
for item in list(cwd.iterdir())[:10]:  # First 10 items
    print(f"  {'[DIR]' if item.is_dir() else '[FILE]'} {item.name}")

# List with glob patterns:
print("\nPython files:")
for py_file in cwd.glob("*.py"):
    print(f"  {py_file.name}")

# Recursive glob:
print("\nAll .py files recursively:")
for py_file in cwd.rglob("*.py"):
    print(f"  {py_file}")

# ------------------------------------------------------------
# 16.6 CREATING AND DELETING
# ------------------------------------------------------------

# Create directory:
new_dir = Path("test_pathlib_dir")
new_dir.mkdir(exist_ok=True)

# Create nested directories:
nested = Path("test_pathlib_dir/sub1/sub2")
nested.mkdir(parents=True, exist_ok=True)

# Create a file:
(new_dir / "test.txt").write_text("test content")

# Delete file:
(new_dir / "test.txt").unlink(missing_ok=True)

# ------------------------------------------------------------
# 16.7 MOVING AND COPYING
# ------------------------------------------------------------
import shutil

src = Path("test_pathlib_dir/test.txt")
src.write_text("move me")

# Rename/Move:
dst = src.rename(src.parent / "moved.txt")
print(f"Moved to: {dst}")

# Copy:
shutil.copy(dst, dst.parent / "copied.txt")

# ------------------------------------------------------------
# 16.8 PRACTICAL PATTERNS
# ------------------------------------------------------------

# Pattern 1: Find files by extension
def find_files(directory, extension):
    return list(Path(directory).rglob(f"*{extension}"))

# Pattern 2: Get file info
def file_info(path):
    p = Path(path)
    if not p.exists():
        return None
    stat = p.stat()
    return {
        "name": p.name,
        "size": stat.st_size,
        "modified": stat.st_mtime,
        "is_file": p.is_file(),
        "extension": p.suffix,
    }

# Pattern 3: Ensure directory exists
def ensure_dir(path):
    Path(path).mkdir(parents=True, exist_ok=True)

# Pattern 4: Safe file writing (write to temp, then rename)
def safe_write(path, content):
    temp = Path(str(path) + ".tmp")
    temp.write_text(content)
    temp.rename(path)

# ============================================================
# CLEANUP
# ============================================================
import shutil
for d in ["test_pathlib_dir"]:
    if Path(d).exists():
        shutil.rmtree(d)
for f in ["test_file.txt", "test_file.bin"]:
    if Path(f).exists():
        Path(f).unlink()
