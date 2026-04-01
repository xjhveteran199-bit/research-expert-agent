#!/usr/bin/env python3
"""
Upload this project to GitHub
上传项目到GitHub

Run this script to initialize git and push to GitHub.
Requires: git CLI installed and configured with your credentials.

Usage:
    python upload_to_github.py
"""

import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent
REPO_NAME = "research-expert-agent"
GITHUB_USERNAME = "your-github-username"  # Change this!


def run_cmd(cmd: str, cwd: Path = PROJECT_ROOT) -> tuple:
    """Run a shell command and return (stdout, stderr, returncode)."""
    result = subprocess.run(
        cmd,
        shell=True,
        cwd=cwd,
        capture_output=True,
        text=True
    )
    return result.stdout, result.stderr, result.returncode


def check_git_installed() -> bool:
    """Check if git is installed."""
    stdout, _, rc = run_cmd("git --version")
    if rc == 0:
        print(f"✓ Git found: {stdout.strip()}")
        return True
    print("✗ Git not found. Please install git first.")
    return False


def check_git_configured() -> bool:
    """Check if git user is configured."""
    stdout, _, _ = run_cmd("git config --global user.name")
    if stdout.strip():
        print(f"✓ Git user: {stdout.strip()}")
        return True
    print("✗ Git user not configured. Run:")
    print("   git config --global user.name 'Your Name'")
    print("   git config --global user.email 'your@email.com'")
    return False


def init_repo() -> bool:
    """Initialize git repository."""
    print("\n[1/5] Initializing git repository...")
    
    git_dir = PROJECT_ROOT / ".git"
    if git_dir.exists():
        print("  ✓ Repository already initialized")
        return True
    
    stdout, stderr, rc = run_cmd("git init")
    if rc == 0:
        print("  ✓ Git repository initialized")
        return True
    print(f"  ✗ Failed: {stderr}")
    return False


def create_gitignore():
    """Create .gitignore for Python project."""
    gitignore_content = """
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
venv/
ENV/
env/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Jupyter
.ipynb_checkpoints/

# Confidential
*.mhtml
*.local
"""
    
    gitignore_path = PROJECT_ROOT / ".gitignore"
    with open(gitignore_path, 'w', encoding='utf-8') as f:
        f.write(gitignore_content.strip())
    print("  ✓ .gitignore created")


def make_initial_commit() -> bool:
    """Create initial commit."""
    print("\n[2/5] Creating initial commit...")
    
    stdout, stderr, rc = run_cmd("git status")
    if rc != 0:
        print(f"  ✗ Failed: {stderr}")
        return False
    
    # Add all files
    stdout, stderr, rc = run_cmd("git add -A")
    if rc != 0:
        print(f"  ✗ git add failed: {stderr}")
        return False
    print("  ✓ Files staged")
    
    # Check if there are changes to commit
    stdout, _, _ = run_cmd("git diff --cached --stat")
    if not stdout.strip():
        print("  ⚠ Nothing to commit (all files ignored or unchanged)")
        return True
    
    # Initial commit
    stdout, stderr, rc = run_cmd('git commit -m "Initial commit: Research Expert Agent v1.0"')
    if rc == 0:
        print(f"  ✓ Initial commit created: {stdout[:60].strip()}")
        return True
    print(f"  ✗ Commit failed: {stderr}")
    return False


def create_remote() -> bool:
    """Create GitHub repository and add remote."""
    print("\n[3/5] Creating GitHub repository...")
    
    print(f"  ⚠ Please create a repo at: https://github.com/new")
    print(f"  ⚠ Then run:")
    print(f"     git remote add origin https://github.com/{GITHUB_USERNAME}/{REPO_NAME}.git")
    print(f"     git push -u origin main")
    
    # Check if remote exists
    stdout, _, _ = run_cmd("git remote -v")
    if "origin" in stdout:
        print(f"  ✓ Remote already configured")
        return True
    
    return True  # User will set up manually


def push_to_github() -> bool:
    """Push to GitHub."""
    print("\n[4/5] Pushing to GitHub...")
    
    remote_url = f"https://github.com/{GITHUB_USERNAME}/{REPO_NAME}.git"
    
    # Set remote
    stdout, stderr, rc = run_cmd(f"git remote add origin {remote_url}")
    if rc != 0:
        if "already exists" in stderr.lower():
            print("  ✓ Remote origin already exists")
        else:
            print(f"  ⚠ Remote setup: {stderr.strip()}")
    
    # Try to push
    print(f"  → Pushing to {remote_url}")
    print("  (You may be prompted for GitHub credentials)")
    
    stdout, stderr, rc = run_cmd("git push -u origin main")
    
    if rc == 0:
        print("  ✓ Successfully pushed to GitHub!")
        print(f"  → View your repo at: https://github.com/{GITHUB_USERNAME}/{REPO_NAME}")
        return True
    else:
        print(f"  ✗ Push failed: {stderr}")
        print("  Please push manually:")
        print(f"     git push -u origin main")
        return False


def print_next_steps():
    """Print next steps for user."""
    print("""
[5/5] Next Steps
================

1. Clone your repo on other machines:
   git clone https://github.com/{username}/{repo}.git

2. Update literature database:
   Edit KNOWLEDGE/literature_database.md with new papers

3. Add new domain profiles:
   Edit ENGINES/expert.py -> DOMAIN_TEMPLATES

4. Run the agent:
   python agent.py --interactive
   python agent.py --query "your question"

5. Expand the system:
   - Add more search APIs (Web of Science, PubMed)
   - Add citation management integration
   - Add paper PDF download capability
   - Add Overton/Semantic Scholar API for summaries

GitHub repo: https://github.com/{username}/{repo}
""".format(username=GITHUB_USERNAME, repo=REPO_NAME))


def main():
    print("=" * 60)
    print("📤 Upload Research Expert Agent to GitHub")
    print("=" * 60)
    print()

    # Check prerequisites
    if not check_git_installed():
        sys.exit(1)

    if not check_git_configured():
        print()
        response = input("Continue anyway? (y/n): ")
        if response.lower() != 'y':
            sys.exit(0)

    # Create .gitignore
    create_gitignore()

    # Initialize repo
    if not init_repo():
        sys.exit(1)

    # Create initial commit
    if not make_initial_commit():
        sys.exit(1)

    # Create remote
    if not create_remote():
        sys.exit(1)

    # Push
    push_to_github()

    # Next steps
    print_next_steps()


if __name__ == "__main__":
    main()
