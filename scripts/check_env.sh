#!/usr/bin/env bash
set -e

poetry --version
poetry env info
poetry run python -c "import torch, torchvision, torchaudio, librosa, pandas, sklearn, numpy; print('OK')"
