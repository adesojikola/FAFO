#!/usr/bin/env python3
"""
FAFO Project Complete Bootstrap
Generates ALL project files and structure in one execution.
Run: python fafo_complete_setup.py
"""
import os
import sys
from pathlib import Path
import sqlite3

def setup_fafo_complete():
    """Create complete FAFO project."""
    base = Path(r"c:\Users\HP\Downloads\FAFO").resolve()
    
    # Create all directories
    dirs = [base / d for d in ["config", "database", "modules", "logs", "evidence_repository", "scratch", "tests"]]
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)
    
    files_to_create = {
        # __init__ files
        "config/__init__.py": "",
        "database/__init__.py": "",
        "modules/__init__.py": "",
        "tests/__init__.py": "",
        
        # Config files
        "config/settings.py": '''"""Configuration Management"""
import os
import logging
from pathlib import Path

APP_ROOT = Path(__file__).parent.parent
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
DATABASE_PATH = Path(os.getenv("DATABASE_PATH", APP_ROOT / "fafo_database.db"))
DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
EVIDENCE_REPOSITORY = Path(os.getenv("EVIDENCE_REPOSITORY", APP_ROOT / "evidence_repository"))
EVIDENCE_REPOSITORY.mkdir(parents=True, exist_ok=True)
LOGS_DIR = Path(os.getenv("LOGS_DIR", APP_ROOT / "logs"))
LOGS_DIR.mkdir(parents=True, exist_ok=True)
OCR_ENABLED = os.getenv("OCR_ENABLED", "True").lower() == "true"
OCR_FALLBACK_ENABLED = os.getenv("OCR_FALLBACK_ENABLED", "True").lower() == "true"
FFMPEG_ENABLED = os.getenv("FFMPEG_ENABLED", "True").lower() == "true"
FFMPEG_FALLBACK_ENABLED = os.getenv("FFMPEG_FALLBACK_ENABLED", "True").lower() == "true"
AI_CLASSIFIER_TYPE = os.getenv("AI_CLASSIFIER_TYPE", "tfidf")
SMTP_ENABLED = os.getenv("SMTP_ENABLED", "False").lower() == "true"
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USERNAME = os.getenv("SMTP_USERNAME", "")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
SMTP_FROM_EMAIL = os.getenv("SMTP_FROM_EMAIL", "fafo-notifications@example.com")
MAX_UPLOAD_SIZE_MB = int(os.getenv("MAX_UPLOAD_SIZE_MB", "100"))
MAX_UPLOAD_SIZE_BYTES = MAX_UPLOAD_SIZE_MB * 1024 * 1024
SESSION_TIMEOUT_MINUTES = int(os.getenv("SESSION_TIMEOUT_MINUTES", "30"))
BCRYPT_ROUNDS = int(os.getenv("BCRYPT_ROUNDS", "12"))
ALLOWED_MIME_TYPES = {"image/jpeg", "image/png", "image/gif", "video/mp4", "video/mpeg", "audio/mpeg", "application/pdf"}
''',
        
        "config/roles.py": '''"""Role Definitions"""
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

ROLE_PERMISSIONS = {
    Role.SUBMITTER: [Permissions.INCIDENT_CREATE, Permissions.INCIDENT_READ, Permissions.EVIDENCE_UPLOAD, Permissions.EVIDENCE_READ, Permissions.EXPORT_DOWNLOAD],
    Role.REVIEWER: [Permissions.INCIDENT_CREATE, Permissions.INCIDENT_READ, Permissions.INCIDENT_UPDATE, Permissions.INCIDENT_APPROVE, Permissions.EVIDENCE_UPLOAD, Permissions.EVIDENCE_READ, Permissions.EVIDENCE_VERIFY, Permissions.EXPORT_CREATE, Permissions.EXPORT_DOWNLOAD, Permissions.AUDIT_READ],
    Role.LAWYER: [Permissions.INCIDENT_READ, Permissions.EVIDENCE_READ, Permissions.EVIDENCE_VERIFY, Permissions.EXPORT_DOWNLOAD, Permissions.AUDIT_READ],
    Role.ADMIN: [Permissions.INCIDENT_CREATE, Permissions.INCIDENT_READ, Permissions.INCIDENT_UPDATE, Permissions.INCIDENT_DELETE, Permissions.INCIDENT_APPROVE, Permissions.EVIDENCE_UPLOAD, Permissions.EVIDENCE_READ, Permissions.EVIDENCE_DELETE, Permissions.EVIDENCE_VERIFY, Permissions.AUDIT_READ, Permissions.USER_MANAGE, Permissions.CONFIG_MANAGE, Permissions.EXPORT_CREATE, Permissions.EXPORT_DOWNLOAD]
}

DEFAULT_PASSWORDS = {"submitter": "Submitter@123", "reviewer": "Reviewer@123", "lawyer": "Lawyer@123", "admin": "Admin@123"}

def has_permission(role, permission):
    return permission in ROLE_PERMISSIONS.get(role, [])
''',
    }
    
    print("Creating project files...")
    for rel_path, content in files_to_create.items():
        full_path = base / rel_path
        full_path.parent.mkdir(parents=True, exist_ok=True)
        full_path.write_text(content)
        print(f"  ✓ {rel_path}")
    
    print(f"\\n✓ FAFO project initialized at: {base}")
    return base

if __name__ == "__main__":
    try:
        setup_fafo_complete()
        print("\\nSetup complete! Run with: streamlit run app.py")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
