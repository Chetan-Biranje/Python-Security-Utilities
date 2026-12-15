<p align="center">
  <a href="https://github.com/Chetan-Biranje"><img src="https://raw.githubusercontent.com/Chetan-Biranje/Chetan-Biranje/5111ad7a69727a059cb723284364beec35255274/assets/shadex-command-center.svg" width="760" alt="ShadeX at a neon-blue cybersecurity command center"></a>
</p>
<p align="center">
  <a href="https://github.com/Chetan-Biranje">Researcher profile</a> ·
  <a href="https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio">Research portfolio</a> ·
  <a href="https://chetanbiranje.medium.com/">Research notes</a>
</p>

# Python security utilities

Part of the [SHADEX Research Portfolio](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio).

## Historical work

A historical Python security utilities repository was recorded. Original utilities are not included in this reconstruction.

## Publication status

Retrospective research summary prepared with AI assistance. The original implementation, reports and raw evidence are not included. Newly written recommendations are not evidence of completed tests.

## Documentation

- [Technical analysis and remediation](docs/RESEARCH.md)
- [Responsible disclosure](SECURITY.md)

## Reproducibility

- [Research protocol](docs/REPRODUCIBILITY.md)

- [New synthetic Python lab](labs/test_synthetic_lab.py)
- [CI workflow](.github/workflows/lab-tests.yml)

Run locally: `python -m unittest discover -s labs -p "test_*.py" -v`. This is a new AI-assisted educational example, not recovered historical code. Test outcomes remain unverified.

## CSV educational example

- [Utility](examples/csv_duplicate_remover.py)
- [Tests](tests/test_csv_duplicate_remover.py)
- [Usage and limitations](docs/csv-tool-guide.md)

Uses the Python standard library; do not use untrusted CSV output in spreadsheets without formula-safety controls.

## Source and example checklist

Use this checklist alongside [Reproducibility](#reproducibility).

- [ ] Open each source link and check that the cited passage supports the claim for the stated version. Record the title and date checked.
- [ ] Label invented inputs and expected outputs as synthetic. For example, `example.org` in a sample report is a placeholder. Remove private identifiers and credentials.
- [ ] Mark a result as confirmed only when a reviewer can reproduce it from the recorded steps, environment and observed output. Otherwise label it unverified.

## First contribution

Read the [contribution guide](CONTRIBUTING.md) and start with [this documentation issue](https://github.com/Chetan-Biranje/Python-Security-Utilities/issues/3). See [LICENSE](LICENSE) for Apache 2.0 and [NOTICE](NOTICE) for attribution.

## AI assistance

AI tools may assist with work in this repository. Contributors should review and verify AI-assisted changes before submitting them.
