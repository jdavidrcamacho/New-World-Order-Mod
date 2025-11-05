import os
import re

ROOT_DIR = "."  # folder to scan
NEW_DEATHDATE = "deathdate = { day = 29 month = december year = 1999 }"

# Match lines like: deathdate = { day = 29 month = december year = 1963 }
pattern = re.compile(r"^deathdate\s*=\s*\{.*?\}$", re.IGNORECASE)

def read_file_safely(filepath):
    """Try reading a file using utf-8, fallback to latin-1 if needed."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.readlines()
    except UnicodeDecodeError:
        with open(filepath, "r", encoding="latin-1") as f:
            return f.readlines()

def process_file(filepath: str):
    lines = read_file_safely(filepath)

    modified = False
    new_lines = []
    for line in lines:
        if pattern.match(line.strip()):
            new_lines.append(NEW_DEATHDATE + "\n")
            modified = True
        else:
            new_lines.append(line)

    if modified:
        # Write back in UTF-8 (safe universal choice)
        with open(filepath, "w", encoding="utf-8") as f:
            f.writelines(new_lines)
        print(f"--- Updated: {filepath}")
    else:
        print(f"- No match in: {filepath}")

def main():
    for root, _, files in os.walk(ROOT_DIR):
        for name in files:
            if name.endswith(".txt"):
                filepath = os.path.join(root, name)
                process_file(filepath)

if __name__ == "__main__":
    main()
