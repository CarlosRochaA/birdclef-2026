#!/usr/bin/env bash
set -e

mkdir -p data/raw
kaggle competitions download -c birdclef-2026 -p data/raw
echo "If the download is a zip, unzip it into data/raw/"
