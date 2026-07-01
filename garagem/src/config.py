# =============================================================================
# Configuracoes do sistema.
# Este eh o UNICO arquivo que precisa ser alterado ao trocar de ambiente
# ou ao apontar pra um banco/modelo diferente.
# =============================================================================
USAR_BANCO = False   # True quando o Postgres estiver rodando

# -----------------------------------------------------------------------------
# Banco de dados (PostgreSQL)
# -----------------------------------------------------------------------------
DB_CONFIG = {
    "host":     "localhost",
    "port":     5432,
    "database": "garagem_fac",
    "user":     "postgres",
    "password": "senha_aqui",
}


# -----------------------------------------------------------------------------
# Camera
# -----------------------------------------------------------------------------
CAMERA_INDEX = 0        # 0 = webcam padrao; se tiver camera IP trocar aqui
FLIP_FRAME   = False    # True se a camera estiver espelhada


# -----------------------------------------------------------------------------
# YOLOv8
# -----------------------------------------------------------------------------
MODELO_YOLO      = "plate_detector.pt"   # caminho do .pt treinado em placas
CONFIANCA_MINIMA = 0.5                   # 0.0 a 1.0 - abaixo disso descarta


# -----------------------------------------------------------------------------
# OCR
# -----------------------------------------------------------------------------
USAR_GPU_OCR = False    # True se a maquina tiver CUDA disponivel


# -----------------------------------------------------------------------------
# Regras de negocio
# -----------------------------------------------------------------------------
COOLDOWN_SEGUNDOS = 10  # tempo minimo pra logar a mesma placa de novo