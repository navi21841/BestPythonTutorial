# ============================================================
# TOPIC 18: SUBPROCESS — Running Terminal Commands
# ============================================================
# subprocess lets you run system commands from Python.
# This is ESSENTIAL for automation, DevOps, and building tools.
# ============================================================

import subprocess
import sys

# ------------------------------------------------------------
# 18.1 BASIC COMMAND EXECUTION
# ------------------------------------------------------------

# subprocess.run() — The recommended way to run commands.

# Simple command:
result = subprocess.run(["echo", "Hello, World!"],
                       capture_output=True, text=True)
print(f"Output: {result.stdout}")
print(f"Return code: {result.returncode}")

# On Windows, you might need:
# result = subprocess.run(["cmd", "/c", "echo", "Hello!"],
#                        capture_output=True, text=True)

# ------------------------------------------------------------
# 18.2 CAPTURING OUTPUT
# ------------------------------------------------------------

# capture_output=True captures both stdout and stderr:
result = subprocess.run([sys.executable, "--version"],
                       capture_output=True, text=True)
print(f"Python version: {result.stdout.strip()}")

# Check for errors:
result = subprocess.run(["python", "-c", "print('test')"],
                       capture_output=True, text=True)
if result.returncode == 0:
    print(f"Success: {result.stdout.strip()}")
else:
    print(f"Error: {result.stderr}")

# ------------------------------------------------------------
# 18.3 SHELL COMMANDS
# ------------------------------------------------------------
# shell=True lets you run commands as strings (use carefully!):

# Linux/Mac:
# result = subprocess.run("ls -la", shell=True, capture_output=True, text=True)

# Windows:
# result = subprocess.run("dir", shell=True, capture_output=True, text=True)

# WARNING: shell=True is a SECURITY RISK with user input!
# Never do this:
# subprocess.run(f"echo {user_input}", shell=True)  # DANGEROUS!
# Always use a list instead:
# subprocess.run(["echo", user_input])

# ------------------------------------------------------------
# 18.4 CHECKING FOR ERRORS
# ------------------------------------------------------------
# check=True raises an exception if the command fails:

try:
    subprocess.run(["python", "-c", "import sys; sys.exit(1)"],
                   check=True, capture_output=True, text=True)
except subprocess.CalledProcessError as e:
    print(f"Command failed with return code {e.returncode}")
    print(f"stderr: {e.stderr}")

# ------------------------------------------------------------
# 18.5 PIPING INPUT
# ------------------------------------------------------------
# Pass input to a command's stdin:

result = subprocess.run(["python", "-c", "print(input().upper())"],
                       input="hello world",
                       capture_output=True, text=True)
print(f"Uppercase: {result.stdout.strip()}")

# ------------------------------------------------------------
# 18.6 TIMEOUT
# ------------------------------------------------------------
# Kill a command if it takes too long:

try:
    result = subprocess.run(["python", "-c", "import time; time.sleep(10)"],
                           timeout=2, capture_output=True, text=True)
except subprocess.TimeoutExpired:
    print("Command timed out!")

# ------------------------------------------------------------
# 18.7 Popen — More Control
# ------------------------------------------------------------
# Popen gives you more control over the process.

# Start a process and interact with it:
process = subprocess.Popen(
    ["python", "-c", "print('Hello'); print('World')"],
    stdout=subprocess.PIPE,
    text=True
)

# Read output line by line:
for line in process.stdout:
    print(f"Got: {line.strip()}")

process.wait()
print(f"Return code: {process.returncode}")

# ------------------------------------------------------------
# 18.8 REAL-WORLD PATTERNS
# ------------------------------------------------------------

# Pattern 1: Run and get output as a string
def run_command(cmd):
    """Run a command and return (success, output)."""
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return True, result.stdout.strip()
    except subprocess.CalledProcessError as e:
        return False, e.stderr.strip()

success, output = run_command([sys.executable, "--version"])
print(f"Success: {success}, Output: {output}")

# Pattern 2: Run multiple commands
def run_pipeline(commands):
    """Run a list of commands, stop on first failure."""
    for cmd in commands:
        success, output = run_command(cmd)
        if not success:
            print(f"Failed: {cmd}")
            print(f"Error: {output}")
            return False
        print(f"OK: {cmd}")
    return True

# Pattern 3: Stream output in real-time
def run_streaming(cmd):
    """Run a command and print output as it comes."""
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True)
    for line in process.stdout:
        print(line, end="")
    return process.wait()

# Pattern 4: Run with working directory
def run_in_dir(cmd, directory):
    """Run a command in a specific directory."""
    result = subprocess.run(cmd, cwd=directory,
                           capture_output=True, text=True)
    return result.returncode, result.stdout, result.stderr

# Pattern 5: Git operations
def git_status():
    """Get git status."""
    success, output = run_command(["git", "status", "--short"])
    return output if success else None

def git_commit(message):
    """Create a git commit."""
    success, _ = run_command(["git", "add", "."])
    if not success:
        return False
    success, output = run_command(["git", "commit", "-m", message])
    return success

# ------------------------------------------------------------
# 18.9 SECURITY CONSIDERATIONS
# ------------------------------------------------------------

# DO: Use list of arguments
subprocess.run(["echo", "safe"])

# DO: Use shell=False (default)
subprocess.run(["echo", "safe"], shell=False)

# DON'T: Use shell=True with user input
# subprocess.run(f"echo {user_input}", shell=True)  # INJECTION ATTACK!

# DON'T: Use os.system()
# os.system("echo " + user_input)  # Also vulnerable!

# SAFE way to use shell=True:
def safe_shell_command(cmd_parts):
    """Safely construct a shell command."""
    import shlex
    safe_cmd = " ".join(shlex.quote(str(part)) for part in cmd_parts)
    return subprocess.run(safe_cmd, shell=True, capture_output=True, text=True)

# ============================================================
# MINI PROJECT: Command Runner
# ============================================================
# Build a command runner that:
# 1. Takes a list of commands
# 2. Runs them in sequence
# 3. Captures output and errors
# 4. Generates a report
# 5. Supports timeouts

# YOUR CODE HERE:


# SOLUTION:
from datetime import datetime

class CommandRunner:
    def __init__(self):
        self.results = []

    def run(self, cmd, timeout=30, cwd=None):
        start = datetime.now()
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=timeout,
                cwd=cwd
            )
            elapsed = (datetime.now() - start).total_seconds()
            entry = {
                "command": cmd,
                "returncode": result.returncode,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "elapsed": elapsed,
                "success": result.returncode == 0,
            }
        except subprocess.TimeoutExpired:
            entry = {
                "command": cmd,
                "returncode": -1,
                "stdout": "",
                "stderr": "TIMEOUT",
                "elapsed": timeout,
                "success": False,
            }
        self.results.append(entry)
        return entry

    def report(self):
        print("\n" + "=" * 60)
        print("COMMAND EXECUTION REPORT")
        print("=" * 60)
        for r in self.results:
            status = "PASS" if r["success"] else "FAIL"
            print(f"[{status}] {' '.join(r['command'])}")
            print(f"  Time: {r['elapsed']:.2f}s")
            if r["stdout"]:
                print(f"  Output: {r['stdout'][:100]}...")
            if r["stderr"]:
                print(f"  Error: {r['stderr'][:100]}...")
        print("=" * 60)

# Example usage:
runner = CommandRunner()
runner.run([sys.executable, "--version"])
runner.run([sys.executable, "-c", "print('Hello from Python!')"])
runner.run(["nonexistent_command"])  # This will fail
runner.report()
