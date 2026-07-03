# Sistema de Reconhecimento de Placas — Garagem da Faculdade

Detecta placas de veículos via webcam e identifica o professor dono
consultando um banco de dados.

## Requisitos

- Python 3.10 ou superior
- Git
- Webcam
- (Opcional) PostgreSQL — só se `USAR_BANCO=True` no `config.py`

## Setup

```powershell
git clone <URL_DO_REPO>
cd garagem
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python programa.py