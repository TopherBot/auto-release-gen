#!/usr/bin/env python3
"""auto_release_gen – generate a GitHub Actions workflow for auto releasing.

This tiny script creates `.github/workflows/release.yml` with a basic pipeline
that triggers on new tags, builds a Python distribution, and publishes it to
PyPI.
"""

import argparse
import os
from pathlib import Path

WORKFLOW_PATH = Path('.github/workflows/release.yml')
WORKFLOW_CONTENT = '''
name: Release

on:
  push:
    tags:
      - 'v*'

jobs:
  build-and-publish:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.x'

      - name: Install build tools
        run: |
          python -m pip install --upgrade pip
          pip install build twine

      - name: Build package
        run: python -m build

      - name: Publish to PyPI
        env:
          TWINE_USERNAME: __token__
          TWINE_PASSWORD: ${{{{ secrets.PYPI_TOKEN }}}}
        run: |
          python -m twine upload dist/*
'''


def ensure_dirs(path: Path) -> None:
    """Create parent directories for the given path if they do not exist."""
    path.parent.mkdir(parents=True, exist_ok=True)


def write_workflow(path: Path, content: str) -> None:
    """Write the workflow file, overwriting if it already exists."""
    ensure_dirs(path)
    with path.open('w', encoding='utf-8') as f:
        f.write(content.lstrip('\n'))
    print(f"✅ Workflow generated at {path}")


def main() -> None:
    parser = argparse.ArgumentParser(
        prog='auto-release-gen',
        description='Generate a GitHub Actions workflow for auto‑releasing Python packages.'
    )
    parser.add_argument(
        '--output', '-o',
        default=str(WORKFLOW_PATH),
        help='Path to write the workflow file (default: .github/workflows/release.yml)'
    )
    args = parser.parse_args()

    out_path = Path(args.output)
    if out_path.exists():
        answer = input(f"File {out_path} already exists. Overwrite? [y/N]: ")
        if answer.lower() != 'y':
            print('Aborted.')
            return
    write_workflow(out_path, WORKFLOW_CONTENT)


if __name__ == '__main__':
    main()
