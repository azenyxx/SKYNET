"""Regression tests for the public standalone manifest verifier."""
import hashlib
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from manifest_verify import ManifestError, verify


class ManifestVerifierTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "root"
        self.root.mkdir()
        (self.root / "sub").mkdir()
        self.payload = self.root / "sub" / "evidence.txt"
        self.payload.write_bytes(b"public example only\n")
        self.digest = hashlib.sha256(self.payload.read_bytes()).hexdigest()
        self.manifest = Path(self.temp.name) / "SHA256SUMS"
        self.manifest.write_text(f"{self.digest}  sub/evidence.txt\n")

    def test_valid_file(self):
        self.assertEqual(verify(self.root, self.manifest), (True, []))

    def test_tampered_payload(self):
        self.payload.write_bytes(b"tampered")
        ok, errors = verify(self.root, self.manifest)
        self.assertFalse(ok)
        self.assertIn("MISMATCH sub/evidence.txt", errors)

    def test_missing_file(self):
        self.payload.unlink()
        ok, errors = verify(self.root, self.manifest)
        self.assertFalse(ok)
        self.assertIn("MISSING sub/evidence.txt", errors)

    def test_reject_traversal(self):
        self.manifest.write_text(f"{self.digest}  ../outside.txt\n")
        with self.assertRaises(ManifestError):
            verify(self.root, self.manifest)

    def test_reject_duplicate(self):
        self.manifest.write_text(f"{self.digest}  sub/evidence.txt\n" * 2)
        with self.assertRaises(ManifestError):
            verify(self.root, self.manifest)

    def test_reject_symlink(self):
        link = self.root / "sub" / "link.txt"
        link.symlink_to(self.payload)
        self.manifest.write_text(f"{self.digest}  sub/link.txt\n")
        with self.assertRaises(ManifestError):
            verify(self.root, self.manifest)

    def test_reject_invalid_manifest(self):
        self.manifest.write_text("this is not a valid manifest\n")
        with self.assertRaises(ManifestError):
            verify(self.root, self.manifest)

    def test_reject_empty_manifest(self):
        self.manifest.write_text("")
        with self.assertRaises(ManifestError):
            verify(self.root, self.manifest)


if __name__ == "__main__":
    unittest.main()
