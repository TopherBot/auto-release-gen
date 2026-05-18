# auto-release-gen

A **tiny** Python utility that generates a ready‑to‑use GitHub Actions workflow for automatically releasing your project when a new Git tag is pushed.

## Features
- Zero‑configuration: just run the script and get a complete workflow file.
- Supports Python packages (uses `setup.py` or `pyproject.toml`).
- One‑liner installation via `pip` or direct execution with `python -m`.
- Tiny footprint – only two files.

## Installation
```bash
pip install auto-release-gen
# or, without installing:
python -m auto_release_gen --help
```

## Usage
```bash
# Generate a workflow in the current repo
python -m auto_release_gen
```

The script will create `.github/workflows/release.yml` with a minimal workflow that:
1. Triggers on tag pushes (`v*`).
2. Checks out the repo.
3. Sets up Python.
4. Builds the distribution (`python -m build`).
5. Publishes to PyPI using the `pypi-token` secret.

You can customise the generated workflow by editing the output file after creation.

## License
MIT – see the source for details.
