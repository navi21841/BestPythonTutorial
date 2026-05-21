# ============================================================
# TOPIC 17: SHUTIL — High-Level File Operations
# ============================================================
# shutil (shell utilities) provides high-level operations
# for copying, moving, and deleting files and directories.
# ============================================================

import shutil
import os
from pathlib import Path

# ------------------------------------------------------------
# 17.1 COPYING FILES
# ------------------------------------------------------------

# Create test files:
Path("test_src.txt").write_text("Hello, World!")

# Copy file:
shutil.copy("test_src.txt", "test_dst.txt")         # Returns destination path

# Copy file with metadata (permissions, timestamps):
shutil.copy2("test_src.txt", "test_dst2.txt")        # Preserves metadata

# Copy file content only:
shutil.copyfile("test_src.txt", "test_dst3.txt")     # Just content

# ------------------------------------------------------------
# 17.2 COPYING DIRECTORIES
# ------------------------------------------------------------

# Create test directory structure:
Path("test_src_dir/sub").mkdir(parents=True, exist_ok=True)
Path("test_src_dir/file1.txt").write_text("File 1")
Path("test_src_dir/sub/file2.txt").write_text("File 2")

# Copy entire directory tree:
shutil.copytree("test_src_dir", "test_dst_dir")

# Copy with ignore patterns:
shutil.copytree("test_src_dir", "test_dst_dir2",
                ignore=shutil.ignore_patterns("*.pyc", "__pycache__"))

# ------------------------------------------------------------
# 17.3 MOVING FILES AND DIRECTORIES
# ------------------------------------------------------------

# Move file:
shutil.move("test_dst.txt", "test_moved.txt")

# Move directory:
shutil.move("test_dst_dir2", "test_moved_dir")

# ------------------------------------------------------------
# 17.4 DELETING DIRECTORIES
# ------------------------------------------------------------
# shutil.rmtree() deletes a directory and ALL its contents.
# Use with caution! This is permanent.

# shutil.rmtree("directory_to_delete")

# ------------------------------------------------------------
# 17.5 DISK USAGE
# ------------------------------------------------------------
total, used, free = shutil.disk_usage("/")
print(f"Total: {total // (2**30)} GB")
print(f"Used: {used // (2**30)} GB")
print(f"Free: {free // (2**30)} GB")

# ------------------------------------------------------------
# 17.6 ARCHIVING (ZIP, TAR)
# ------------------------------------------------------------

# Create a zip archive:
shutil.make_archive("test_archive", "zip", "test_src_dir")
print("Created test_archive.zip")

# Extract archive:
Path("extracted").mkdir(exist_ok=True)
shutil.unpack_archive("test_archive.zip", "extracted")
print("Extracted to extracted/")

# Supported formats: zip, tar, gztar, bztar, xztar

# ------------------------------------------------------------
# 17.7 FINDING EXECUTABLES
# ------------------------------------------------------------
python_path = shutil.which("python")
print(f"Python location: {python_path}")

git_path = shutil.which("git")
print(f"Git location: {git_path}")

# ============================================================
# CLEANUP
# ============================================================
for f in ["test_src.txt", "test_dst2.txt", "test_dst3.txt",
          "test_moved.txt", "test_archive.zip"]:
    if Path(f).exists():
        Path(f).unlink()
for d in ["test_src_dir", "test_dst_dir", "test_moved_dir", "extracted"]:
    if Path(d).exists():
        shutil.rmtree(d)
