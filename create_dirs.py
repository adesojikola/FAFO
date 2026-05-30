import os
from pathlib import Path

base = Path(r"c:\Users\HP\Downloads\FAFO")
dirs = [base / d for d in ["config", "database", "modules", "logs", "evidence_repository", "scratch", "tests"]]

for d in dirs:
    d.mkdir(parents=True, exist_ok=True)
    print(f"Created: {d}")

print(f"\nAll directories created successfully at: {base}")
