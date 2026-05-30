import os
from pathlib import Path

# Create all necessary directories
base_dir = Path(r"c:\Users\HP\Downloads\FAFO")
dirs = [
    base_dir / "config",
    base_dir / "database",
    base_dir / "modules",
    base_dir / "logs",
    base_dir / "evidence_repository",
    base_dir / "scratch",
]

for d in dirs:
    d.mkdir(parents=True, exist_ok=True)
    print(f"✓ Created: {d}")

print("All directories initialized successfully!")
