import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from astrovault import inventory, compare

class IntegrityTests(unittest.TestCase):
    def test_added_missing_changed(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root/"a").write_text("old")
            (root/"b").write_text("removed")
            before = inventory(root)
            (root/"a").write_text("new")
            (root/"b").unlink()
            (root/"c").write_text("added")
            self.assertEqual(compare(before,inventory(root)),
                             {"added":["c"],"missing":["b"],"changed":["a"]})
if __name__ == "__main__":
    unittest.main()
