"""Basic secrets scanner for learning. It does not check Git history."""
import re
import sys
from pathlib import Path

PATTERNS = {
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "Private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "GitHub token": re.compile(r"\bghp_[A-Za-z0-9]{36}\b"),
}
SKIP = {".git", ".venv", "venv", "__pycache__", "node_modules"}


def scan(root):
    root = Path(root)
    findings = []
    for path in root.rglob("*"):
        if not path.is_file() or SKIP & set(path.relative_to(root).parts):
            continue
        text = path.read_text(errors="ignore")
        for number, line in enumerate(text.splitlines(), 1):
            for name, pattern in PATTERNS.items():
                if pattern.search(line):
                    findings.append((str(path), number, name))
    return findings


if __name__ == "__main__":
    target = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    if not target.is_dir():
        sys.exit(f"Not a folder: {target}")
    results = scan(target)
    for file, line, name in results:
        print(f"{file}:{line}: possible {name}")
    sys.exit(1 if results else 0)
