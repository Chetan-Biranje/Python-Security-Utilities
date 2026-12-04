"""Remove identical CSV rows without overwriting existing files.
Educational sample; not yet tested for production or spreadsheet formula safety.
"""
import csv
from pathlib import Path


def remove_duplicates(source: Path, output: Path):
    if source.resolve() == output.resolve():
        raise ValueError('Use a separate output file.')
    seen = set()
    written = 0
    with source.open(encoding='utf-8-sig', newline='') as src:
        reader = csv.reader(src)
        header = next(reader, None)
        if header is None:
            raise ValueError('Input CSV is empty.')
        with output.open('x', encoding='utf-8', newline='') as dst:
            writer = csv.writer(dst)
            writer.writerow(header)
            for row in reader:
                key = tuple(row)
                if key not in seen:
                    writer.writerow(row)
                    seen.add(key)
                    written += 1
    return written
