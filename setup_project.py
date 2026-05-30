#!/usr/bin/env python3
"""
FAFO Project Initialization Script
Creates all necessary directories and core configuration files.
"""
import os
import sys
from pathlib import Path

def create_directory_structure():
    """Create all necessary directories."""
    base_dir = Path(r"c:\Users\HP\Downloads\FAFO")
    
    directories = [
        base_dir / "config",
        base_dir / "database", 
        base_dir / "modules",
        base_dir / "logs",
        base_dir / "evidence_repository",
        base_dir / "scratch",
        base_dir / "tests",
    ]
    
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
        print(f"✓ Created directory: {directory}")
    
    return base_dir

def create_init_files(base_dir):
    """Create __init__.py files."""
    init_files = [
        base_dir / "config" / "__init__.py",
        base_dir / "modules" / "__init__.py",
        base_dir / "database" / "__init__.py",
        base_dir / "tests" / "__init__.py",
    ]
    
    for init_file in init_files:
        if not init_file.exists():
            init_file.write_text("# Package initialization\n")
            print(f"✓ Created: {init_file}")

if __name__ == "__main__":
    try:
        base = create_directory_structure()
        create_init_files(base)
        print("\n✓ Project structure initialized successfully!")
        sys.exit(0)
    except Exception as e:
        print(f"✗ Error: {e}", file=sys.stderr)
        sys.exit(1)
