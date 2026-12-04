import csv
import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('csv_tool', Path(__file__).resolve().parents[1] / 'examples' / 'csv_duplicate_remover.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class CsvTests(unittest.TestCase):
    def test_duplicates_and_original(self):
        with tempfile.TemporaryDirectory() as directory:
            src = Path(directory) / 'input.csv'
            dst = Path(directory) / 'output.csv'
            original = 'name,age\nA,20\nA,20\nB,21\n'
            src.write_text(original, encoding='utf-8')
            self.assertEqual(module.remove_duplicates(src, dst), 2)
            self.assertEqual(src.read_text(), original)
            with dst.open(newline='') as stream:
                self.assertEqual(list(csv.reader(stream)), [['name','age'],['A','20'],['B','21']])
            with self.assertRaises(FileExistsError):
                module.remove_duplicates(src, dst)
            with self.assertRaises(ValueError):
                module.remove_duplicates(src, src)
