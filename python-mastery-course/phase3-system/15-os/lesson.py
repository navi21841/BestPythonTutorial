# ============================================================
# TOPIC 15: OS MODULE
# ============================================================
# The os module lets Python interact with the operating system.
# Files, directories, environment variables, processes — all
# accessible through os.
# ============================================================

import os

# ------------------------------------------------------------
# 15.1 CURRENT DIRECTORY AND PATH
# ------------------------------------------------------------

# Get current working directory:
cwd = os.getcwd()
print(f"Current directory: {cwd}")

# Change directory:
# os.chdir("/path/to/directory")

# Get user's home directory:
home = os.path.expanduser("~")
print(f"Home directory: {home}")

# ------------------------------------------------------------
# 15.2 LISTING FILES AND DIRECTORIES
# ------------------------------------------------------------

# List files in current directory:
files = os.listdir(".")
print(f"Files: {files}")

# List specific directory:
# files = os.listdir("/path/to/directory")

# List with full paths:
full_paths = [os.path.join(".", f) for f in os.listdir(".")]
print(f"Full paths: {full_paths}")

# ------------------------------------------------------------
# 15.3 CREATING DIRECTORIES
# ------------------------------------------------------------

# Create single directory:
os.makedirs("test_dir/sub_dir", exist_ok=True)
# exist_ok=True prevents error if directory already exists

# Create with os.mkdir (single level only):
if not os.path.exists("single_dir"):
    os.mkdir("single_dir")

# ------------------------------------------------------------
# 15.4 REMOVING FILES AND DIRECTORIES
# ------------------------------------------------------------

# Remove a file:
# os.remove("filename.txt")

# Remove empty directory:
# os.rmdir("empty_dir")

# Remove directory tree:
# import shutil
# shutil.rmtree("directory_with_contents")

# ------------------------------------------------------------
# 15.5 PATH OPERATIONS
# ------------------------------------------------------------

# Join paths (cross-platform):
path = os.path.join("folder", "subfolder", "file.txt")
print(f"Joined path: {path}")

# Get filename from path:
print(os.path.basename("/home/user/file.txt"))  # file.txt

# Get directory from path:
print(os.path.dirname("/home/user/file.txt"))   # /home/user

# Split path into (dir, file):
print(os.path.split("/home/user/file.txt"))     # ('/home/user', 'file.txt')

# Get file extension:
print(os.path.splitext("file.txt"))              # ('file', '.txt')

# Check if path exists:
print(os.path.exists("/home/user"))              # True or False

# Check if it's a file or directory:
print(os.path.isfile("lesson.py"))               # True
print(os.path.isdir("test_dir"))                 # True

# Get absolute path:
print(os.path.abspath("."))                      # Full path

# Get file size:
print(os.path.getsize("lesson.py"))              # Size in bytes

# ------------------------------------------------------------
# 15.6 ENVIRONMENT VARIABLES
# ------------------------------------------------------------

# Get all environment variables:
# for key, value in os.environ.items():
#     print(f"{key}={value}")

# Get specific variable:
path = os.environ.get("PATH", "Not found")
print(f"PATH: {path[:100]}...")

# Set environment variable (for current process):
os.environ["MY_VAR"] = "hello"

# ------------------------------------------------------------
# 15.7 WALKING DIRECTORY TREES
# ------------------------------------------------------------
# os.walk() recursively walks through directories.

# Create test structure:
os.makedirs("test_walk/sub1/sub2", exist_ok=True)
with open("test_walk/file1.txt", "w") as f:
    f.write("test")
with open("test_walk/sub1/file2.txt", "w") as f:
    f.write("test")
with open("test_walk/sub1/sub2/file3.txt", "w") as f:
    f.write("test")

print("\nWalking directory tree:")
for dirpath, dirnames, filenames in os.walk("test_walk"):
    print(f"Directory: {dirpath}")
    print(f"  Subdirectories: {dirnames}")
    print(f"  Files: {filenames}")

# Find all Python files in a tree:
print("\nAll .txt files:")
for dirpath, dirnames, filenames in os.walk("test_walk"):
    for filename in filenames:
        if filename.endswith(".txt"):
            full_path = os.path.join(dirpath, filename)
            print(f"  {full_path}")

# ------------------------------------------------------------
# 15.8 PROCESS INFORMATION
# ------------------------------------------------------------

# Get process ID:
print(f"Process ID: {os.getpid()}")

# Get parent process ID:
print(f"Parent PID: {os.getppid()}")

# Get login name:
print(f"User: {os.getlogin()}")

# ------------------------------------------------------------
# 15.9 FILE PERMISSIONS AND STATS
# ------------------------------------------------------------

# Get file stats:
stat = os.stat("lesson.py")
print(f"Size: {stat.st_size} bytes")
print(f"Modified: {stat.st_mtime}")

# Check permissions:
print(f"Readable: {os.access('lesson.py', os.R_OK)}")
print(f"Writable: {os.access('lesson.py', os.W_OK)}")
print(f"Executable: {os.access('lesson.py', os.X_OK)}")

# ============================================================
# CLEANUP
# ============================================================
import shutil
for d in ["test_dir", "single_dir", "test_walk"]:
    if os.path.exists(d):
        shutil.rmtree(d)
