#!/usr/bin/env bash
set -e

echo "Installing dependencies with Poetry..."
poetry install --no-root

echo "Validating environment..."
poetry run python -c "import torch, torchvision, torchaudio, librosa, pandas, sklearn, numpy; print('OK')"
