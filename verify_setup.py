import shutil
import sqlite3
import subprocess
import sys


def run(command: list[str]) -> str:
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True,
        )
        return result.stdout.strip()
    except Exception as exc:
        return f"ERROR: {exc}"


print("=== Python ===")
print(sys.version)

print("\n=== pip ===")
print(run([sys.executable, "-m", "pip", "--version"]))

print("\n=== SQLite ===")
print(f"SQLite OK: {sqlite3.sqlite_version}")

print("\n=== Git ===")
git_path = shutil.which("git")
print(f"git path: {git_path}")
print(run(["git", "--version"]) if git_path else "Git not found")

print("\n=== VS Code CLI ===")
code_path = shutil.which("code")
print(f"code path: {code_path}")
print(run(["code", "--version"]) if code_path else "code command not found")

print("\nSetup verification completed.")
