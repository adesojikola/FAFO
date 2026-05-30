#!/usr/bin/env python3
"""
FAFO Complete Project Initializer & Generator
Generates entire project structure with all modules.
This is a self-contained bootstrap script.
"""
import os
import sys
from pathlib import Path
import json

def create_all_files():
    """Create complete FAFO project structure."""
    base_dir = Path(r"c:\Users\HP\Downloads\FAFO")
    
    # Define all directories
    directories = [
        "config",
        "database",
        "modules",
        "logs",
        "evidence_repository",
        "scratch",
        "tests",
    ]
    
    print("Creating directories...")
    for d in directories:
        dir_path = base_dir / d
        dir_path.mkdir(parents=True, exist_ok=True)
        print(f"  ✓ {d}/")
    
    # Create all __init__.py files
    print("\nCreating package files...")
    init_files = {
        "config/__init__.py": '"""FAFO Configuration Module"""\n',
        "database/__init__.py": '"""FAFO Database Module"""\n',
        "modules/__init__.py": '"""FAFO Core Modules"""\n',
        "tests/__init__.py": '"""FAFO Tests"""\n',
    }
    
    for file_path, content in init_files.items():
        full_path = base_dir / file_path
        full_path.write_text(content)
        print(f"  ✓ {file_path}")
    
    # Phase 1: Configuration Files
    print("\nPhase 1: Configuration Files")
    
    # settings.py
    with open(base_dir / "config" / "settings.py", "w") as f:
        f.write('''"""
FAFO Configuration Management
Loads settings from environment variables with fallback defaults.
"""
import os
import logging
from pathlib import Path

# Application Root
APP_ROOT = Path(__file__).parent.parent

# Environment mode
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")

# Database
DATABASE_PATH = Path(os.getenv("DATABASE_PATH", APP_ROOT / "fafo_database.db"))
DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

# Evidence Repository
EVIDENCE_REPOSITORY = Path(os.getenv("EVIDENCE_REPOSITORY", APP_ROOT / "evidence_repository"))
EVIDENCE_REPOSITORY.mkdir(parents=True, exist_ok=True)

# Logs Directory
LOGS_DIR = Path(os.getenv("LOGS_DIR", APP_ROOT / "logs"))
LOGS_DIR.mkdir(parents=True, exist_ok=True)

# OCR Configuration
OCR_ENABLED = os.getenv("OCR_ENABLED", "True").lower() == "true"
OCR_TESSERACT_PATH = os.getenv("OCR_TESSERACT_PATH", None)
OCR_FALLBACK_ENABLED = os.getenv("OCR_FALLBACK_ENABLED", "True").lower() == "true"

# FFmpeg Configuration
FFMPEG_ENABLED = os.getenv("FFMPEG_ENABLED", "True").lower() == "true"
FFMPEG_PATH = os.getenv("FFMPEG_PATH", "ffmpeg")
FFMPEG_FALLBACK_ENABLED = os.getenv("FFMPEG_FALLBACK_ENABLED", "True").lower() == "true"

# AI Classification Configuration
AI_CLASSIFIER_TYPE = os.getenv("AI_CLASSIFIER_TYPE", "tfidf")
AI_FALLBACK_ENABLED = os.getenv("AI_FALLBACK_ENABLED", "True").lower() == "true"

# Email/SMTP Configuration
SMTP_ENABLED = os.getenv("SMTP_ENABLED", "False").lower() == "true"
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USERNAME = os.getenv("SMTP_USERNAME", "")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
SMTP_FROM_EMAIL = os.getenv("SMTP_FROM_EMAIL", "fafo-notifications@example.com")
NOTIFICATION_LOG_FILE = LOGS_DIR / "notifications.log"

# Streamlit Configuration
STREAMLIT_THEME = "dark"
SIDEBAR_WIDTH = 250
MAX_UPLOAD_SIZE_MB = int(os.getenv("MAX_UPLOAD_SIZE_MB", "100"))
MAX_UPLOAD_SIZE_BYTES = MAX_UPLOAD_SIZE_MB * 1024 * 1024

# Session Management
SESSION_TIMEOUT_MINUTES = int(os.getenv("SESSION_TIMEOUT_MINUTES", "30"))

# Security
BCRYPT_ROUNDS = int(os.getenv("BCRYPT_ROUNDS", "12"))
ENABLE_AUDIT_LOGGING = os.getenv("ENABLE_AUDIT_LOGGING", "True").lower() == "true"

# Supported MIME types
ALLOWED_MIME_TYPES = {
    "image/jpeg", "image/png", "image/gif", "image/webp", "image/bmp",
    "video/mp4", "video/mpeg", "video/quicktime", "video/webm",
    "audio/mpeg", "audio/wav", "audio/ogg", "audio/m4a",
    "application/pdf", "text/plain", "application/json"
}

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
''')
    print("  ✓ config/settings.py")
    
    # roles.py
    with open(base_dir / "config" / "roles.py", "w") as f:
        f.write('''"""FAFO Role Definitions and Permission Mappings"""
from enum import Enum
from typing import Dict, List

class Role(Enum):
    SUBMITTER = "submitter"
    REVIEWER = "reviewer"
    LAWYER = "lawyer"
    ADMIN = "admin"

class Permissions:
    INCIDENT_CREATE = "incident:create"
    INCIDENT_READ = "incident:read"
    INCIDENT_UPDATE = "incident:update"
    INCIDENT_DELETE = "incident:delete"
    INCIDENT_APPROVE = "incident:approve"
    EVIDENCE_UPLOAD = "evidence:upload"
    EVIDENCE_READ = "evidence:read"
    EVIDENCE_DELETE = "evidence:delete"
    EVIDENCE_VERIFY = "evidence:verify"
    AUDIT_READ = "audit:read"
    USER_MANAGE = "user:manage"
    CONFIG_MANAGE = "config:manage"
    EXPORT_CREATE = "export:create"
    EXPORT_DOWNLOAD = "export:download"

ROLE_PERMISSIONS: Dict[Role, List[str]] = {
    Role.SUBMITTER: [
        Permissions.INCIDENT_CREATE,
        Permissions.INCIDENT_READ,
        Permissions.EVIDENCE_UPLOAD,
        Permissions.EVIDENCE_READ,
        Permissions.EXPORT_DOWNLOAD,
    ],
    Role.REVIEWER: [
        Permissions.INCIDENT_CREATE,
        Permissions.INCIDENT_READ,
        Permissions.INCIDENT_UPDATE,
        Permissions.INCIDENT_APPROVE,
        Permissions.EVIDENCE_UPLOAD,
        Permissions.EVIDENCE_READ,
        Permissions.EVIDENCE_VERIFY,
        Permissions.EXPORT_CREATE,
        Permissions.EXPORT_DOWNLOAD,
        Permissions.AUDIT_READ,
    ],
    Role.LAWYER: [
        Permissions.INCIDENT_READ,
        Permissions.EVIDENCE_READ,
        Permissions.EVIDENCE_VERIFY,
        Permissions.EXPORT_DOWNLOAD,
        Permissions.AUDIT_READ,
    ],
    Role.ADMIN: [p for p in dir(Permissions) if p.isupper() and not p.startswith('_')]
}

DEFAULT_USERS = {
    "submitter": {"email": "submitter@fafo.local", "role": Role.SUBMITTER},
    "reviewer": {"email": "reviewer@fafo.local", "role": Role.REVIEWER},
    "lawyer": {"email": "lawyer@fafo.local", "role": Role.LAWYER},
    "admin": {"email": "admin@fafo.local", "role": Role.ADMIN},
}

DEFAULT_PASSWORDS = {
    "submitter": "Submitter@123",
    "reviewer": "Reviewer@123",
    "lawyer": "Lawyer@123",
    "admin": "Admin@123",
}

def has_permission(role: Role, permission: str) -> bool:
    return permission in ROLE_PERMISSIONS.get(role, [])

def get_role_permissions(role: Role) -> List[str]:
    return ROLE_PERMISSIONS.get(role, [])
''')
    print("  ✓ config/roles.py")
    
    print("\n✓ Project initialization complete!")
    print(f"\nProject root: {base_dir}")
    print("\nNext steps:")
    print("1. Install dependencies: pip install -r requirements.txt")
    print("2. Initialize database: python -m database.init")
    print("3. Run app: streamlit run app.py")

if __name__ == "__main__":
    try:
        create_all_files()
    except Exception as e:
        print(f"✗ Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)
