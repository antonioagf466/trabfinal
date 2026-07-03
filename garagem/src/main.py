# =============================================================================
# Orquestrador do sistema.
#
# Logica de entrada/saida (toggle por placa):
#   - Placa detectada e NAO esta na garagem  -> ENTRADA
#       * Cadastrada?  nome = nome do professor
#       * Nao cadast.? nome = "nao_cadastrado_" + placa
#       * Insere em garagem + insere em log (entrada_saida='entrada')
#
#   - Placa detectada e JA esta na garagem   -> SAIDA
#       * Recupera o nome que estava em garagem
#       * Remove de garagem + insere em log (entrada_saida='saida')
#
#   - Cooldown por placa evita entrada/saida em loop enquanto o carro
#     esta parado sob a camera.
# =============================================================================

import cv2
from datetime import datetime, timedelta

from src.config import COOLDOWN_SEGUNDOS, USAR_BANCO, PREFIXO_NAO_CADASTRADO
from src.vision import DetectorDePlacas

# Escolhe qual "banco" usar em tempo de import - real ou mock
if USAR_BANCO:
    from src.db import (
        consultar_professor, consultar_garagem,
        adicionar_garagem,   remover_garagem,
        registrar_log,
    )
else:
    from src.db_mock import (
        consultar_professor, consultar_garagem,
        adicionar_garagem,   remover_garagem,
        registrar_log,
    )


def executar():
    detector   = DetectorDePlacas()
    ultimo_log = {}                                     # placa -> datetime
    cooldown   = timedelta(seconds=COOLDOWN_SEGUNDOS)

    msg     = ""
    cor_msg = (0, 255, 0)

    try:
        while True:
            frame = detector.ler_frame()
            if frame is None:
                break

            for placa, (x, y, w, h) in detector.detectar_placas(frame):
                # Desenha retangulo em volta da placa detectada
                cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

                agora = datetime.now()

                # Respeita cooldown - evita processar a mesma placa varias
                # vezes por segundo enquanto o carro passa devagar
                if placa in ultimo_log and (agora - ultimo_log[placa]) <= cooldown:
                    continue

                # Verifica se ja esta na garagem = decide entre entrada/saida
                ocupante = consultar_garagem(placa)

                if ocupante is None:
                    msg, cor_msg = _processar_entrada(placa, agora)
                else:
                    msg, cor_msg = _processar_saida(placa, ocupante, agora)

                ultimo_log[placa] = agora

            # HUD - texto no canto superior esquerdo
            cv2.putText(frame, msg, (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, cor_msg, 2)
            cv2.imshow("Reconhecimento de Placas - Garagem", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        detector.liberar()


# -----------------------------------------------------------------------------
def _processar_entrada(placa: str, agora: datetime) -> tuple[str, tuple]:
    """Registra a entrada de um veiculo na garagem + log."""
    prof = consultar_professor(placa)
    nome = prof["nome"] if prof else f"{PREFIXO_NAO_CADASTRADO}{placa}"

    adicionar_garagem(nome, placa, agora)
    registrar_log(nome, placa, agora, "entrada")

    if prof:
        print(f"[{agora:%H:%M:%S}] ENTRADA: {nome} - Placa {placa}")
        return f"ENTRADA: {placa} -> {nome}", (0, 255, 0)     # verde
    else:
        print(f"[{agora:%H:%M:%S}] ENTRADA: {nome}")
        return f"ENTRADA: {placa} - NAO CADASTRADA", (0, 165, 255)   # laranja


# -----------------------------------------------------------------------------
def _processar_saida(placa: str, ocupante: dict, agora: datetime) -> tuple[str, tuple]:
    """Registra a saida de um veiculo da garagem + log."""
    nome = ocupante["nome"]

    remover_garagem(placa)
    registrar_log(nome, placa, agora, "saida")

    print(f"[{agora:%H:%M:%S}] SAIDA:   {nome} - Placa {placa}")
    return f"SAIDA: {placa} -> {nome}", (255, 0, 0)   # azul