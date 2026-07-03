# =============================================================================
# Configuracoes do sistema.
# Este eh o UNICO arquivo que precisa ser alterado ao trocar de ambiente
# ou ao apontar pra um banco/modelo diferente.
# =============================================================================


# -----------------------------------------------------------------------------
# Banco de dados (PostgreSQL)
# -----------------------------------------------------------------------------
DB_CONFIG = {
    "host":     "localhost",
    "port":     5432,
    "database": "garagem_fac",
    "user":     "postgres",
    "password": "AnimateWeapon",
}

USAR_BANCO = False   # True quando o Postgres estiver rodando


# -----------------------------------------------------------------------------
# Camera
# -----------------------------------------------------------------------------
CAMERA_INDEX = 0        # 0 = webcam padrao; camera IP trocar aqui
FLIP_FRAME   = False    # True se a camera estiver espelhada


# -----------------------------------------------------------------------------
# YOLOv8
# -----------------------------------------------------------------------------
MODELO_YOLO      = "plate_detector.pt"
CONFIANCA_MINIMA = 0.5


# -----------------------------------------------------------------------------
# OCR
# -----------------------------------------------------------------------------
USAR_GPU_OCR = False


# -----------------------------------------------------------------------------
# Regras de negocio
# -----------------------------------------------------------------------------
# Tempo minimo entre eventos da mesma placa. Precisa ser alto porque a camera
# le a mesma placa varias vezes por segundo - senao entrada/saida ficam
# em loop constante enquanto o carro passa.
COOLDOWN_SEGUNDOS = 60

# Prefixo usado no campo "nome" quando a placa nao esta cadastrada.
# O nome final vira: PREFIXO_NAO_CADASTRADO + placa
# Ex: placa XYZ9K88 nao cadastrada -> nome = "nao_cadastrado_XYZ9K88"
# Facilita rastreabilidade sem precisar criar IDs sequenciais artificiais.
PREFIXO_NAO_CADASTRADO = "nao_cadastrado_"