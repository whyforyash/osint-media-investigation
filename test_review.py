import tempfile
import unittest
from pathlib import Path
from review import ROOT, locate, manifest, compare, read_audio

class ReviewTests(unittest.TestCase):
    def test_known_matches(self):
        self.assertEqual(list(compare(ROOT/"evidence")), [
            "B.wav in A.wav at 2.891-6.219 s",
            "C.wav in A.wav at 2.891-6.219 s",
            "B.wav = C.wav (identical PCM)"])

    def test_alignment(self):
        self.assertEqual(locate(b"xababzab", b"ab"), 3)
        self.assertIsNone(locate(b"xaby", b"ab"))

    def test_modified_sample(self):
        _, data = read_audio(ROOT/"evidence"/"B.wav")
        self.assertIsNone(locate(data, bytes([data[0] ^ 1]) + data[1:]))

    def test_manifest(self):
        self.assertEqual(manifest(ROOT/"evidence"), (ROOT/"SHA256SUMS").read_text())

    def test_hash_change(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/"clip.wav"
            path.write_bytes(b"abc")
            first = manifest(path.parent)
            path.write_bytes(b"abd")
            self.assertNotEqual(first, manifest(path.parent))
