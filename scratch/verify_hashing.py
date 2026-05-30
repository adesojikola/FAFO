"""
FAFO Verification Test Script: Cryptographic Hashing and Tamper Detection
Tests the hashing and integrity checking module by simulating file uploads,
performing baseline validation, modifying disk files, and asserting tampering is caught.
Emoji-free to prevent Windows CP1252 UnicodeEncodeErrors.
"""
import sys
import shutil
from pathlib import Path

# Add project root to path for imports
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from config.settings import EVIDENCE_REPOSITORY
from modules import hashing
from modules import repository

def run_forensics_verification_test():
    print("="*60)
    print("RUNNING FAFO DIGITAL FORENSICS TAMPER-DETECTION TESTING")
    print("="*60)
    
    test_key = "INC-TEST-9999"
    test_dir = repository.get_incident_dir(test_key)
    
    # Clean up any leftover test data
    if test_dir.exists():
        shutil.rmtree(test_dir)
        
    print(f"1. Creating physical mock folder vault at: {test_dir.name}/")
    repos = repository.create_incident_repository(test_key)
    
    # Create two mock evidence files
    screenshot_file = repos["screenshots"] / "evidence_snap.png"
    document_file = repos["documents"] / "confidential_chat.txt"
    
    print("2. Generating raw evidence files mock data...")
    screenshot_file.write_bytes(b"PNG_MOCK_IMAGE_DATA_1234567890_OK")
    document_file.write_text("Custodian Note: User handle @malicious threatened victim at 19:42 UTC.")
    
    # Run checksum generation
    print("3. Generating companion cryptographic manifest (hashes.json)...")
    manifest_path = hashing.generate_hashes_json(test_key)
    print(f"   [+] hashes.json created at: {manifest_path.relative_to(project_root).as_posix()}")
    
    # Assert initial validity
    print("4. Running baseline verification check...")
    report1 = hashing.verify_incident_integrity(test_key)
    print(f"   Status: {report1['status']} | Message: {report1['message']}")
    assert report1["is_valid"] == True, "Failed baseline verification!"
    print("   [+] BASELINE FORENSIC INTEGRITY PASSED.")
    
    # Simulating Tampering: Modify document_file content
    print("\n5. Simulating unauthorized file tampering: Altering chat.txt on disk...")
    document_file.write_text("Custodian Note: User handle @malicious threatened victim at 19:42 UTC. [ALTERED BY HACKER]")
    
    # Verify tampered status
    report2 = hashing.verify_incident_integrity(test_key)
    print(f"   Status: {report2['status']} | Message: {report2['message']}")
    assert report2["is_valid"] == False, "Failed to catch tampering!"
    assert report2["status"] == "TAMPERED", f"Incorrect status: {report2['status']}"
    assert len(report2["tampered_files"]) == 1, "Wrong number of tampered files listed!"
    print(f"   Details: File '{report2['tampered_files'][0]['file']}' was detected as modified.")
    print("   [+] TAMPER DETECTION CAUGHT DISK MODIFICATIONS SUCCESSFULLY.")
    
    # Restore file and simulate Deletion: Remove screenshot_file
    print("\n6. Restoring file and simulating deletion: Removing evidence_snap.png from disk...")
    document_file.write_text("Custodian Note: User handle @malicious threatened victim at 19:42 UTC.") # restore
    screenshot_file.unlink() # delete
    
    # Verify incomplete status
    report3 = hashing.verify_incident_integrity(test_key)
    print(f"   Status: {report3['status']} | Message: {report3['message']}")
    assert report3["is_valid"] == False, "Failed to catch deletion!"
    assert len(report3["missing_files"]) == 1, "Wrong number of missing files listed!"
    print(f"   Details: File '{report3['missing_files'][0]}' was detected as deleted/missing.")
    print("   [+] DELETION DETECTION CAUGHT DISK REMOVAL SUCCESSFULLY.")
    
    # Simulate Untracked File Addition
    print("\n7. Simulating untracked files insertion (hacking logs into directory)...")
    screenshot_file.write_bytes(b"PNG_MOCK_IMAGE_DATA_1234567890_OK") # restore
    untracked_file = repos["documents"] / "malicious_script.sh"
    untracked_file.write_text("rm -rf /") # untracked file
    
    # Verify untracked status
    report4 = hashing.verify_incident_integrity(test_key)
    print(f"   Status: {report4['status']} | Message: {report4['message']}")
    assert report4["is_valid"] == False, "Failed to catch untracked file!"
    assert len(report4["untracked_files"]) == 1, "Wrong number of untracked files listed!"
    print(f"   Details: File '{report4['untracked_files'][0]}' was detected as untracked.")
    print("   [+] UNTRACKED FILE DETECTION CAUGHT UNAUTHORIZED INSERTIONS SUCCESSFULLY.")
    
    # Clean up test repo
    print("\n8. Cleaning up forensic mock directories...")
    repository.delete_incident_repository(test_key)
    print("   [+] test_incident directory removed.")
    
    print("="*60)
    print("ALL CRYPTOGRAPHIC INTEGRITY VERIFICATION TESTS PASSED SUCCESSFULLY!")
    print("="*60)

if __name__ == "__main__":
    try:
        run_forensics_verification_test()
    except AssertionError as ae:
        print(f"\n[-] ASSERTION FAULT: {str(ae)}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"\n[-] UNEXPECTED TEST FAILURE: {str(e)}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)
