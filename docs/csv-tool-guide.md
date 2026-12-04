# CSV utility guide

Requires Python 3.10+ and the standard library. Run `python -m unittest discover -s tests -p test_csv_duplicate_remover.py`. Import the example function and pass separate pathlib.Path input and output objects. Output must not exist. Exact duplicate rows are removed; the first occurrence is retained. Large files consume memory; malformed CSV and spreadsheet formula injection require additional handling. Use synthetic data for testing.
