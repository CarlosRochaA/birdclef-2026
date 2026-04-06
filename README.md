# BirdCLEF 2026

Repositorio base para desarrollo competitivo en Kaggle con **PyTorch + audio**, usando **WSL2 + Ubuntu 22.04 + VS Code + Poetry**.

## Objetivo

Tener un entorno reproducible para:

- exploración de `train.csv` y `sample_submission.csv`
- entrenamiento de modelos de audio
- validación local
- generación de una inferencia final compatible con Kaggle

## Stack

- WSL2 + Ubuntu 22.04
- Python 3.10
- Poetry
- PyTorch / Torchaudio
- Librosa / SoundFile
- JupyterLab

## Estructura

```text
birdclef-2026/
├── artifacts/
│   ├── checkpoints/
│   ├── exports/
│   ├── oof/
│   └── thresholds/
├── configs/
├── data/
│   ├── external/
│   ├── folds/
│   ├── processed/
│   └── raw/
├── docs/
├── kaggle_submit/
├── notebooks/
├── scripts/
├── src/
│   ├── data/
│   ├── inference/
│   ├── models/
│   ├── training/
│   └── utils/
├── .gitignore
├── .python-version
├── pyproject.toml
└── README.md
```

## Setup rápido

### 1) Clonar repositorio

```bash
git clone <repo-url>
cd birdclef-2026
```

### 2) Instalar dependencias

```bash
poetry install --no-root
```

### 3) Validar entorno

```bash
poetry run python -c "import torch, torchvision, torchaudio, librosa, pandas, sklearn, numpy; print('OK')"
```

## Datos

No subir `data/raw/` al repositorio.

Para descargar la competencia:

Descargar kaggle.json desde:
https://www.kaggle.com/settings/account

## Kaggle CLI (fuera de Poetry)

```bash
sudo apt update
sudo apt install python3-pip -y
pip3 install --user kaggle

echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc

mkdir -p ~/.kaggle
mv /mnt/c/Users/TU_USUARIO/Downloads/kaggle.json ~/.kaggle/
chmod 600 ~/.kaggle/kaggle.json

kaggle competitions download -c birdclef-2026
unzip birdclef-2026.zip -d data/raw/
```

## Convenciones

- `src/`: código reutilizable
- `notebooks/`: exploración y pruebas
- `scripts/`: comandos reproducibles
- `artifacts/`: outputs de entrenamiento e inferencia
- `kaggle_submit/`: notebook o script final de submit

## Próximos pasos sugeridos

1. inspeccionar `train.csv`
2. inspeccionar `sample_submission.csv`
3. parsear `row_id`
4. construir pipeline de ventanas + mel spectrogram
5. entrenar baseline PyTorch
