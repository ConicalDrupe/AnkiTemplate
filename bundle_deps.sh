#!/bin/bash
# Installs addon dependencies into addon/external/ for Anki addon packaging.
# Anki bundles its own Python, so dependencies not included in Anki must be vendored here.
# requests is excluded — Anki already bundles it.
set -e
uv pip install --target=addon/external genanki
echo "Done. Commit addon/external/ to include in addon distribution."
