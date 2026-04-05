# Setup realizado para BirdCLEF 2026

Este documento resume los pasos ejecutados para dejar listo el entorno de desarrollo del proyecto.

## 1. Base del sistema

Se validó el soporte de virtualización en Windows y se instaló:

- WSL2
- Ubuntu 22.04.5 LTS

### Validación

```bash
lsb_release -a
```

Resultado esperado:

```text
Distributor ID: Ubuntu
Description:    Ubuntu 22.04.5 LTS
Release:        22.04
Codename:       jammy
```

## 2. VS Code sobre WSL

Se utilizó Visual Studio Code conectado al entorno Linux de WSL.

### Validación

```bash
uname -a
pwd
which python3
```

Resultado de referencia:

```text
Linux ... microsoft-standard-WSL2 ...
/home/carlos
/usr/bin/python3
```

## 3. Poetry

Se instaló Poetry y se agregó al `PATH`.

### Validación

```bash
poetry --version
which poetry
```

Resultado de referencia:

```text
Poetry (version 2.3.3)
/home/carlos/.local/bin/poetry
```

## 4. Proyecto base

Se creó el proyecto `birdclef-2026` con Poetry usando el formato moderno `pyproject.toml`.

Para instalar dependencias sin empaquetar el proyecto:

```bash
poetry install --no-root
```

## 5. Ajuste de Python del proyecto

Se definió:

```toml
requires-python = ">=3.10,<3.14"
```

Esto evita conflictos de resolución con librerías modernas no compatibles con todas las versiones futuras.

## 6. Dependencias instaladas

Se dejó instalado el stack base:

- torch
- torchvision
- torchaudio
- numpy
- pandas
- scikit-learn
- matplotlib
- tqdm
- librosa
- soundfile
- jupyterlab

## 7. Validación final

```bash
poetry run python -c "import torch, torchvision, torchaudio, librosa, pandas, sklearn, numpy; print('OK')"
```

Resultado esperado:

```text
OK
```

## Recomendación de trabajo en equipo

No compartir la máquina virtual.

Sí compartir:

- repositorio Git
- `pyproject.toml`
- `poetry.lock`
- `README.md`
- scripts de setup
- documentación de pasos
