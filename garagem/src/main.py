# =============================================================================
# Orquestrador do sistema.
# Junta visao + banco + interface (janela OpenCV).
#
# Quando USAR_BANCO=False no config.py, ignora o Postgres e usa dados mock -
# util pra testar so a parte de visao (camera + YOLO + OCR) sem depender
# do banco estar rodando.
# =============================================================================

import cv2
from datetime import datetime, timedelta

from src.config import COOLDOWN_SEGUNDOS, USAR_BANCO
from src.vision import DetectorDePlacas
from src.db     import consultar_professor, registrar_entrada


# Mock usado quando USAR_BANCO=False
PROFESSOR_MOCK = {
    "id": 1,
    "nome": "Prof. Teste (mock)",
    "departamento": "Mock",
}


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
                pode_logar = (
                    placa not in ultimo_log
                    or (agora - ultimo_log[placa]) > cooldown
                )

                # Consulta no banco (se ativo) ou usa mock pra teste offline
                if USAR_BANCO:
                    prof = consultar_professor(placa)
                else:
                    prof = PROFESSOR_MOCK

                if prof:
                    msg     = f"{placa} -> {prof['nome']}"
                    cor_msg = (0, 255, 0)   # verde
                else:
                    msg     = f"{placa} - NAO CADASTRADA"
                    cor_msg = (0, 0, 255)   # vermelho

                if pode_logar:
                    _logar(placa, prof, agora)
                    ultimo_log[placa] = agora

            # HUD - texto no canto superior esquerdo
            cv2.putText(frame, msg, (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, cor_msg, 2)
            cv2.imshow("Reconhecimento de Placas - Garagem", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        detector.liberar()


def _logar(placa: str, prof: dict | None, agora: datetime) -> None:
    """Loga no console e (se USAR_BANCO=True) persiste no banco."""
    prof_id = prof["id"] if prof else None

    if prof:
        print(f"[{agora:%H:%M:%S}] ENTRADA: {prof['nome']} "
              f"({prof['departamento']}) - Placa {placa}")
    else:
        print(f"[{agora:%H:%M:%S}] ALERTA: placa {placa} NAO cadastrada")

    if USAR_BANCO:
        registrar_entrada(placa, prof_id, agora)