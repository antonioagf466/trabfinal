# =============================================================================
# Cria um subset ROBUSTO do dataset pra treino de qualidade.
# Opcao C: 4000 train / 600 valid / 300 test
# Tempo de treino estimado: ~3-4h em CPU
# =============================================================================

import shutil
import random
from pathlib import Path


# -----------------------------------------------------------------------------
# CONFIGURACAO
# -----------------------------------------------------------------------------
ORIGEM  = Path(r"C:\Users\antonio-filho\Downloads\License Plate.v1i.yolov8")
DESTINO = Path(r"C:\Users\antonio-filho\Documents\senac\dataset_subset_robusto")

QTD_TRAIN = 4000
QTD_VALID = 600
QTD_TEST  = 300

SEED = 42   # fixo pra reproducibilidade (mesmo subset toda vez que rodar)
# -----------------------------------------------------------------------------


def copiar_subset(split: str, quantidade: int):
    """Copia N imagens aleatorias + labels correspondentes de um split."""
    origem_img = ORIGEM / split / "images"
    origem_lbl = ORIGEM / split / "labels"

    destino_img = DESTINO / split / "images"
    destino_lbl = DESTINO / split / "labels"

    destino_img.mkdir(parents=True, exist_ok=True)
    destino_lbl.mkdir(parents=True, exist_ok=True)

    # Lista todas as imagens disponiveis
    todas = list(origem_img.iterdir())
    print(f"[{split}] Total disponivel: {len(todas)} | Selecionando: {quantidade}")

    # Amostra aleatoria fixa (seed) - garante reproducibilidade
    random.seed(SEED)
    selecionadas = random.sample(todas, min(quantidade, len(todas)))

    for img in selecionadas:
        # Copia a imagem
        shutil.copy2(img, destino_img / img.name)

        # Copia o label correspondente (mesmo nome, extensao .txt)
        label = origem_lbl / (img.stem + ".txt")
        if label.exists():
            shutil.copy2(label, destino_lbl / label.name)


if __name__ == "__main__":
    copiar_subset("train", QTD_TRAIN)
    copiar_subset("valid", QTD_VALID)
    copiar_subset("test",  QTD_TEST)
    print(f"\n✓ Subset criado em: {DESTINO}")