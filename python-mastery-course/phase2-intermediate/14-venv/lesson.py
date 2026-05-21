# ============================================================
# TOPIC 14: VIRTUAL ENVIRONMENTS
# ============================================================
# Virtual environments are isolated Python installations.
# Each project gets its own set of packages, avoiding conflicts.
#
# WHY?
# - Project A needs requests v2.28, Project B needs requests v2.31
# - Don't pollute your system Python with project packages
# - Makes projects reproducible and shareable
# ============================================================

# ------------------------------------------------------------
# 14.1 CREATING A VIRTUAL ENVIRONMENT
# ------------------------------------------------------------
# Terminal commands (run in your project folder):

# Create a virtual environment:
# python -m venv venv

# This creates a "venv" folder with an isolated Python.

# ------------------------------------------------------------
# 14.2 ACTIVATING THE VIRTUAL ENVIRONMENT
# ------------------------------------------------------------

# Windows (Command Prompt):
# venv\Scripts\activate.bat

# Windows (PowerShell):
# venv\Scripts\Activate.ps1

# Windows (Git Bash / WSL):
# source venv/Scripts/activate

# Mac/Linux:
# source venv/bin/activate

# You'll see (venv) in your terminal prompt when active.

# To deactivate:
# deactivate

# ------------------------------------------------------------
# 14.3 INSTALLING PACKAGES WITH pip
# ------------------------------------------------------------
# pip = Python's package installer

# Install a package:
# pip install requests

# Install specific version:
# pip install requests==2.28.0

# Install minimum version:
# pip install requests>=2.28.0

# Upgrade a package:
# pip install --upgrade requests

# Uninstall:
# pip uninstall requests

# List installed packages:
# pip list

# Show package info:
# pip show requests

# ------------------------------------------------------------
# 14.4 REQUIREMENTS.TXT
# ------------------------------------------------------------
# Freeze current packages to a file:
# pip freeze > requirements.txt

# This creates a file like:
# requests==2.28.0
# urllib3==1.26.12
# certifi==2022.9.24

# Install from requirements.txt:
# pip install -r requirements.txt

# This lets anyone recreate your exact environment!

# ------------------------------------------------------------
# 14.5 PROJECT STRUCTURE
# ------------------------------------------------------------
# A well-organized project looks like this:

# my_project/
# ├── venv/                  # Virtual environment (don't commit!)
# ├── src/                   # Source code
# │   ├── __init__.py
# │   ├── main.py
# │   └── utils.py
# ├── tests/                 # Tests
# │   ├── __init__.py
# │   └── test_main.py
# ├── data/                  # Data files
# │   └── input.csv
# ├── .gitignore             # Files to ignore in git
# ├── requirements.txt       # Package dependencies
# ├── README.md              # Project documentation
# └── setup.py               # Package configuration (optional)

# .gitignore should include:
# venv/
# __pycache__/
# *.pyc
# .env
# .DS_Store

# ------------------------------------------------------------
# 14.6 PIP TOOLS AND MODERN ALTERNATIVES
# ------------------------------------------------------------

# pip-tools (compile locked dependencies):
# pip install pip-tools
# Create requirements.in with loose pins:
#   requests>=2.28
#   flask>=2.0
# Compile to requirements.txt:
#   pip-compile requirements.in
# Install:
#   pip-sync requirements.txt

# Poetry (modern dependency manager):
# pip install poetry
# poetry init                  # Create pyproject.toml
# poetry add requests          # Add dependency
# poetry install               # Install all dependencies
# poetry shell                 # Activate virtual env

# pipenv (another alternative):
# pip install pipenv
# pipenv install requests
# pipenv shell

# ------------------------------------------------------------
# 14.7 ENVIRONMENT VARIABLES
# ------------------------------------------------------------
# Store secrets and config outside your code.

import os

# Read environment variables:
api_key = os.environ.get("API_KEY", "default_value")
debug = os.environ.get("DEBUG", "false").lower() == "true"

# Set environment variables (in terminal):
# Windows: set API_KEY=your_key_here
# Mac/Linux: export API_KEY=your_key_here

# Using .env files with python-dotenv:
# pip install python-dotenv

# Create .env file:
# API_KEY=your_secret_key
# DATABASE_URL=sqlite:///db.sqlite
# DEBUG=true

# Load in Python:
# from dotenv import load_dotenv
# load_dotenv()
# api_key = os.environ.get("API_KEY")

# NEVER commit .env files! Add to .gitignore.

# ------------------------------------------------------------
# 14.8 VENV AUTOMATION SCRIPT
# ------------------------------------------------------------

def setup_project(project_name):
    """Create a new project with virtual environment."""
    import subprocess
    import os

    # Create project directory
    os.makedirs(project_name, exist_ok=True)
    os.makedirs(os.path.join(project_name, "src"), exist_ok=True)
    os.makedirs(os.path.join(project_name, "tests"), exist_ok=True)

    # Create virtual environment
    subprocess.run(["python", "-m", "venv", os.path.join(project_name, "venv")])

    # Create .gitignore
    gitignore_content = """venv/
__pycache__/
*.pyc
.env
.DS_Store
*.egg-info/
dist/
build/
"""
    with open(os.path.join(project_name, ".gitignore"), "w") as f:
        f.write(gitignore_content)

    # Create empty requirements.txt
    with open(os.path.join(project_name, "requirements.txt"), "w") as f:
        f.write("")

    # Create main.py
    main_content = '''def main():
    print("Hello from {}!")

if __name__ == "__main__":
    main()
'''.format(project_name)

    with open(os.path.join(project_name, "src", "main.py"), "w") as f:
        f.write(main_content)

    print(f"Project '{project_name}' created!")
    print(f"Next steps:")
    print(f"  cd {project_name}")
    print(f"  source venv/bin/activate  (or venv\\Scripts\\activate on Windows)")
    print(f"  pip install <packages>")
    print(f"  python src/main.py")

# Uncomment to create a new project:
# setup_project("my_new_project")

# ============================================================
# BEST PRACTICES
# ============================================================

# 1. ALWAYS use virtual environments
# 2. ALWAYS create requirements.txt
# 3. NEVER commit venv/ to git
# 4. NEVER commit .env files
# 5. Use .gitignore properly
# 6. Pin versions in requirements.txt for reproducibility
# 7. Use python-dotenv for environment variables

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: Create a virtual environment
# 1. Create a new folder "my_project"
# 2. Create a virtual environment inside it
# 3. Activate it
# 4. Install the "requests" package
# 5. Create requirements.txt
# 6. Deactivate

# EXERCISE 2: Project setup
# Create a complete project structure with:
# - src/ directory with main.py
# - tests/ directory
# - requirements.txt
# - .gitignore
# - README.md

# EXERCISE 3: Environment variables
# 1. Create a .env file with API_KEY and DEBUG
# 2. Install python-dotenv
# 3. Write a script that reads and uses these variables

# ============================================================
# CLEANUP
# ============================================================
# Delete the sample files created during this lesson:

import os

files_to_clean = ["sample.txt", "output.txt", "log.txt",
                  "binary.dat", "data.json", "users.csv",
                  "users_dict.csv"]

for f in files_to_clean:
    if os.path.exists(f):
        os.remove(f)
        print(f"Deleted {f}")
