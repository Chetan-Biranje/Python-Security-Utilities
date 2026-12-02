"""New AI-assisted offline synthetic regression example; not recovered research evidence."""
import hashlib
import unittest


def digest(data):
    if not isinstance(data, bytes):
        raise TypeError("bytes required")
    return hashlib.sha256(data).hexdigest()

class Tests(unittest.TestCase):
    def test_known_vector(self):
        self.assertEqual(digest(b"abc"),"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
    def test_changes(self):
        self.assertNotEqual(digest(b"abc"),digest(b"abd"))
    def test_type(self):
        with self.assertRaises(TypeError):
            digest("abc")

if __name__ == "__main__":
    unittest.main()
