# =============================================================================
# Cria um subset menor do dataset pra treino rapido de teste.
# Copia N imagens (e seus labels correspondentes) do dataset original
# pra uma nova pasta que sera usada como "dataset reduzido".
# =============================================================================

import shutil
import random
from pathlib import Path


# -----------------------------------------------------------------------------
# CONFIGURACAO - ajuste os caminhos e quantidades conforme necessario
# -----------------------------------------------------------------------------
ORIGEM  = Path(r"C:\Users\ANTONIOAUGUSTOGERALD\Downloads\License Plate.v1i.yolov8")   # onde ta o dataset original
DESTINO = Path(r"C:\Users\ANTONIOAUGUSTOGERALD\Downloads\License Plate.v1i.yolov8\testzinho")   # onde vai o subset

QTD_TRAIN = 500
QTD_VALID = 100
QTD_TEST  = 50

SEED = 42   # deixa fixo pra reproducibilidade (mesmo subset toda vez que rodar)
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