# FAFO: Secure Multimedia Evidence Logging and Incident Preservation Platform

FAFO (Facts, Accountability, Forensics, and Observation) is a private, enterprise-grade digital forensics and cybersecurity incident response evidence management platform. It is designed to securely preserve digital evidence (such as online harassment, cyberbullying, doxxing, and threats), maintain evidence integrity using cryptographic hashing, track chain-of-custody, and facilitate secure review and legal-ready exports.

This system is built using **Streamlit** (Frontend) and **Python/SQLite** (Backend) in a modular, secure, and highly visual cyber-forensics dark theme.

---

## User Review Required

We have analyzed the system dependencies and identified critical structural requirements that need user attention.

> [!IMPORTANT]
> **System Binary Dependencies & Fallbacks**
> 1. **OCR Screenshot Text Extraction (`pytesseract`):** The Tesseract OCR engine binary is not pre-installed on this system. We have designed a robust, automatic **Mock/Rule-Based OCR Fallback** system. If Tesseract is unavailable, the system will gracefully process images, log the fallback action, search for common text patterns (e.g., handles, URLs, keywords) using simple image metadata/regex heuristics, and allow manual text insertion/correction without crashing.
> 2. **Video Forensic Processing (`ffmpeg`):** FFmpeg is not pre-installed on the host system. We have designed a **Python-Native Video Fallback**. If FFmpeg is missing, the system will use pure Python binary headers parsing (or standard libraries like `wave` or basic metadata readers) to extract video duration/resolution, generate text placeholder thumbnails, and log a diagnostic warning instead of raising hard errors.
> 3. **AI/ML Engine Models:** Large models (e.g., `transformers`, `spacy`) require heavy downloads. To keep the app fast and reliable, the default AI classification module will use a lightweight **scikit-learn TF-IDF classifier** or **Regex-Keyword Matcher** running fully offline, with custom parameters that can be overridden via `.env`.

> [!TIP]
> **Recommended User Configuration**
> To test the email alert system, you will need to provide valid SMTP details (e.g., a Gmail App Password or SendGrid API key) in the `.env` file. A mock email logger is enabled by default to write notification emails to `/logs/notifications.log` for offline testing.

---

## Open Questions

> [!NOTE]
> We have framed our default design decisions to meet all prompt criteria perfectly. However, please review the following technical options:
> - **Authentication Credentials Storage:** We propose pre-populating standard passwords in `config/roles.py` (hashed in DB) for simple deployment, but supporting active user additions and password updates via the Admin panel. Let us know if you prefer an external OAuth/IDP provider.
> - **Evidence Repository Storage Path:** The default folder is `evidence_repository/` in the application root, but this can be pointed to an absolute external pathway (e.g. C:/FAFO_Vault) or a cloud-mounted drive via the `.env` configuration.

---

## Proposed Changes

We will construct a fully modular structure inside the `c:\Users\HP\Downloads\FAFO` directory. Let's outline the components:

### 1. Configuration & Core Framework

Custom roles, system-wide variables, database settings, and high-fidelity cyber-forensics styles.

#### [NEW] [settings.py](file:///c:/Users/HP/Downloads/FAFO/config/settings.py)
Manages configuration loads from `.env`, path initialization, and fallback diagnostic flags.

#### [NEW] [roles.py](file:///c:/Users/HP/Downloads/FAFO/config/roles.py)
Defines roles (`SUBMITTER`, `REVIEWER`, `LAWYER`, `ADMIN`) and their exact permission mapping flags.

#### [NEW] [utils.py](file:///c:/Users/HP/Downloads/FAFO/modules/utils.py)
Helper utilities for UTC timestamp formatting, human-readable file sizes, and Streamlit custom UI styling injection.

---

### 2. Database & Storage Architecture

A robust SQLite persistence layer and structured directory layouts to ensure file-integrity tracking.

#### [NEW] [schema.sql](file:///c:/Users/HP/Downloads/FAFO/database/schema.sql)
SQL declarations to build the normalized database architecture:
- `users`: Authentication details, role records.
- `incidents`: Submissions metadata, category, severity, status, timestamps.
- `evidence`: File upload details, MIME types, storage paths, and cryptographic SHA-256 hashes.
- `ocr_results`: Text previews, confidence scores, extraction parameters.
- `ai_analysis`: Suggested categories, scores, human approval indicators.
- `video_metadata`: Duration, codecs, resolution details.
- `audit_logs`: User, action, timestamp, and IP address for tamper-proof logging.

#### [NEW] [incident_manager.py](file:///c:/Users/HP/Downloads/FAFO/modules/incident_manager.py)
Data access object for creating, updating, and querying incident cases and status flags.

#### [NEW] [repository.py](file:///c:/Users/HP/Downloads/FAFO/modules/repository.py)
Handles creation and locking of the dedicated forensic folders:
`evidence_repository/incident_XXXX/` with folders for `screenshots`, `videos`, `audio`, and `documents`.

---

### 3. Security & Forensics Layer

Implements strong session management, cryptographic hashing, and path traversal defenses.

#### [NEW] [auth.py](file:///c:/Users/HP/Downloads/FAFO/modules/auth.py)
Manages user sessions, role validations, login visual UI elements, and automatic logouts.

#### [NEW] [security.py](file:///c:/Users/HP/Downloads/FAFO/modules/security.py)
Implements password hashing (bcrypt), filename sanitization, mime-type validation, and path injection filters.

#### [NEW] [hashing.py](file:///c:/Users/HP/Downloads/FAFO/modules/hashing.py)
Performs cryptographic SHA-256 integrity validation on files. Generates the standard `hashes.json` companion file inside the repository folders.

#### [NEW] [audit_logger.py](file:///c:/Users/HP/Downloads/FAFO/modules/audit_logger.py)
Records all actions to the SQLite database and writes an immutable text-based audit tail log.

---

### 4. Forensic Processing Subsystems

Extracts text, analyses content, and generates forensic records.

#### [NEW] [ocr_engine.py](file:///c:/Users/HP/Downloads/FAFO/modules/ocr_engine.py)
Translates image/PDF text using `pytesseract`. Includes a regex-based keyword parser fallback if Tesseract is not installed, writing results to `ocr_results.json`.

#### [NEW] [ai_classifier.py](file:///c:/Users/HP/Downloads/FAFO/modules/ai_classifier.py)
Utilizes `scikit-learn` or keyword lists to categorize incident text and recommend severity levels (Low, Medium, High, Critical), saving suggestions to `ai_analysis.json`.

#### [NEW] [ffmpeg_processor.py](file:///c:/Users/HP/Downloads/FAFO/modules/ffmpeg_processor.py)
Extracts frames and reads video codecs using FFmpeg, falling back to pure Python frame-size detection if FFmpeg is not found, saving data to `video_metadata`.

---

### 5. Unified Dashboard & Portal UI

Streamlit dashboard implementation matching the strict visual standards.

#### [NEW] [app.py](file:///c:/Users/HP/Downloads/FAFO/app.py)
Main UI controller using sidebar controls and secure role-based widgets:
- **Login screen:** Styled cyber-terminal interface.
- **Submitter view:** Form for file uploads, notes, and URL tracking.
- **Reviewer board:** KPI panels, threat analysis metrics, case lists, case approval logs.
- **Lawyer view:** Pure read-only view of approved folders and cryptographic verify panels.
- **Admin panel:** Security audit trail logs viewer and basic user creator.

#### [NEW] [dashboard.py](file:///c:/Users/HP/Downloads/FAFO/modules/dashboard.py)
Draws advanced layout charts, case statistics plots, status grids, and severity banners.

#### [NEW] [lawyer_portal.py](file:///c:/Users/HP/Downloads/FAFO/modules/lawyer_portal.py)
Dedicated restricted interface exposing approved case metadata and download structures.

---

### 6. Integrations & Output

Export tools, mailers, and deployment files.

#### [NEW] [export_manager.py](file:///c:/Users/HP/Downloads/FAFO/modules/export_manager.py)
Assembles a complete `.zip` package comprising all media evidence files along with their respective metadata summaries, `hashes.json`, and forensic details, or produces instant Excel/CSV templates.

#### [NEW] [notifications.py](file:///c:/Users/HP/Downloads/FAFO/modules/notifications.py)
Sends HTML notifications to administrators upon new incident submissions using standard SMTP configs.

#### [NEW] [requirements.txt](file:///c:/Users/HP/Downloads/FAFO/requirements.txt)
Specifies necessary dependencies, carefully pinning stable package versions.

#### [NEW] [README.md](file:///c:/Users/HP/Downloads/FAFO/README.md)
Detailed setup instructions, folder diagrams, default credentials, and security controls guidelines.

---

## Verification Plan

We will perform automated and manual verification procedures to ensure absolute correctness and structural compliance.

### Automated Verification
1. **Database Consistency:** Run integrity check scripts to verify SQLite tables, relationships, and foreign keys.
2. **Cryptographic Hashes Check:** Write a test script inside `scratch/` that uploads a file, asserts that its SHA-256 matches a standard checksum, alters the file on disk, and verifies that the integrity check correctly catches the modification.
3. **Role Enforcement Tests:** Simulate authenticated sessions using pytest/mock variables to ensure a Submitter cannot access Lawyer or Admin views.

### Manual Verification
1. **Visual Testing:** Launch the Streamlit application (`streamlit run app.py`) and visually inspect the custom cyber-security theme, dashboard charts, status cards, and layout elements on different viewport sizes.
2. **File Processing Demonstration:** Upload a sample screenshot and verify that the OCR module extracts text successfully (or prints the fallback diagnosis).
3. **Lawyer Isolation Test:** Log in as a Submitter and upload a new incident. Verify it is not visible on the Lawyer Portal. Log in as an Admin, approve the incident, and then verify that it is fully visible and downloadable from the Lawyer Portal.
4. **Audit Trail Verification:** Inspect the Admin's log table after performing various operations to verify that all actions, roles, and timestamps are accurately recorded.
