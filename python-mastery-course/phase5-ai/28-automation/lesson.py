# ============================================================
# TOPIC 28: PYTHON AUTOMATION
# ============================================================
# Automation is one of Python's greatest strengths.
# Automate repetitive tasks, files, terminal commands, and more.
# ============================================================

import os
import shutil
import subprocess
import json
from pathlib import Path
from datetime import datetime

# ------------------------------------------------------------
# 28.1 FILE AUTOMATION
# ------------------------------------------------------------

# Pattern 1: Organize files by extension
def organize_files(directory):
    """Organize files into folders by extension."""
    for item in Path(directory).iterdir():
        if item.is_file():
            ext = item.suffix[1:] if item.suffix else "no_extension"
            target_dir = Path(directory) / ext
            target_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(target_dir / item.name))
            print(f"Moved {item.name} → {ext}/")

# Pattern 2: Batch rename files
def batch_rename(directory, old_pattern, new_pattern):
    """Rename files matching a pattern."""
    for item in Path(directory).iterdir():
        if item.is_file() and old_pattern in item.name:
            new_name = item.name.replace(old_pattern, new_pattern)
            item.rename(item.parent / new_name)
            print(f"Renamed: {item.name} → {new_name}")

# Pattern 3: Clean old files
def clean_old_files(directory, days=30):
    """Delete files older than N days."""
    import time
    cutoff = time.time() - (days * 86400)

    for item in Path(directory).rglob("*"):
        if item.is_file() and item.stat().st_mtime < cutoff:
            item.unlink()
            print(f"Deleted: {item}")

# Pattern 4: Backup files
def backup_directory(source, backup_dir):
    """Create a timestamped backup."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"{Path(source).name}_{timestamp}"
    backup_path = Path(backup_dir) / backup_name

    shutil.copytree(source, backup_path)
    print(f"Backup created: {backup_path}")
    return backup_path

# ------------------------------------------------------------
# 28.2 TASK AUTOMATION
# ------------------------------------------------------------

# Pattern 1: Run multiple commands
def run_tasks(tasks):
    """Run a list of shell commands."""
    for task in tasks:
        print(f"Running: {task}")
        result = subprocess.run(task, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"  Success: {result.stdout.strip()}")
        else:
            print(f"  Error: {result.stderr.strip()}")

# Pattern 2: Scheduled tasks
import time
from datetime import datetime

def run_at_time(target_time, func, *args):
    """Run a function at a specific time."""
    while True:
        now = datetime.now()
        if now >= target_time:
            func(*args)
            break
        time.sleep(1)

# Pattern 3: Watch directory for changes
def watch_directory(directory, callback):
    """Watch for new files in a directory."""
    seen = set(f.name for f in Path(directory).iterdir())
    print(f"Watching {directory}...")

    while True:
        current = set(f.name for f in Path(directory).iterdir())
        new_files = current - seen

        for new_file in new_files:
            callback(Path(directory) / new_file)

        seen = current
        time.sleep(1)

# Example callback:
def on_new_file(filepath):
    print(f"New file detected: {filepath}")

# ------------------------------------------------------------
# 28.3 TERMINAL AUTOMATION
# ------------------------------------------------------------

class TerminalAutomation:
    """Automate terminal operations."""

    @staticmethod
    def run(cmd, cwd=None):
        """Run a command and return output."""
        result = subprocess.run(
            cmd, shell=True, cwd=cwd,
            capture_output=True, text=True
        )
        return result.returncode, result.stdout, result.stderr

    @staticmethod
    def git_operations(repo_path, message):
        """Run git add, commit, push."""
        commands = [
            f"cd {repo_path} && git add .",
            f"cd {repo_path} && git commit -m '{message}'",
            f"cd {repo_path} && git push",
        ]
        for cmd in commands:
            code, out, err = TerminalAutomation.run(cmd)
            if code != 0:
                print(f"Error: {err}")
                return False
        return True

    @staticmethod
    def install_packages(packages):
        """Install Python packages."""
        cmd = f"pip install {' '.join(packages)}"
        code, out, err = TerminalAutomation.run(cmd)
        return code == 0

# ------------------------------------------------------------
# 28.4 AUTOMATION SCRIPTS
# ------------------------------------------------------------

# Script 1: Project scaffolding
def create_project(name, template="basic"):
    """Create a new project from template."""
    templates = {
        "basic": ["src/", "tests/", "requirements.txt", ".gitignore"],
        "api": ["app/", "tests/", "requirements.txt", ".gitignore", "Dockerfile"],
        "data": ["data/", "notebooks/", "src/", "requirements.txt"],
    }

    structure = templates.get(template, templates["basic"])
    root = Path(name)
    root.mkdir(exist_ok=True)

    for item in structure:
        if item.endswith("/"):
            (root / item).mkdir(parents=True, exist_ok=True)
        else:
            (root / item).touch()

    print(f"Project '{name}' created with {template} template")

# Script 2: Log analyzer
def analyze_logs(log_file):
    """Analyze a log file for errors and warnings."""
    errors = []
    warnings = []

    with open(log_file) as f:
        for line_num, line in enumerate(f, 1):
            if "ERROR" in line:
                errors.append((line_num, line.strip()))
            elif "WARNING" in line:
                warnings.append((line_num, line.strip()))

    print(f"Found {len(errors)} errors and {len(warnings)} warnings")
    return errors, warnings

# Script 3: Data backup automation
def automated_backup():
    """Run daily backups."""
    sources = [
        ("./data", "./backups/data"),
        ("./config", "./backups/config"),
    ]

    for src, dst in sources:
        if Path(src).exists():
            backup_directory(src, dst)

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: File organizer
# Write a script that organizes downloads folder by file type

# EXERCISE 2: Auto-commit
# Write a script that watches for changes and auto-commits

# EXERCISE 3: Log rotation
# Write a script that rotates logs when they get too large
