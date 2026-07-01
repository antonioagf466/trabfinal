# =============================================================================
# Camada de visao computacional.
# Usa YOLOv8n (Ultralytics) treinado em placas + EasyOCR pra ler o texto.
# Roda 100% local - sem chamadas de rede.
# =============================================================================

import re
import cv2
import easyocr
from ultralytics import YOLO

from src.config import (
    CAMERA_INDEX, FLIP_FRAME,
    USAR_GPU_OCR,
    MODELO_YOLO, CONFIANCA_MINIMA,
)


# Regex de placa BR (antiga AAA1234 e Mercosul AAA1A23)
PADRAO_PLACA = re.compile(r"^[A-Z]{3}[0-9][A-Z0-9][0-9]{2}$")


class DetectorDePlacas:
    """Encapsula a camera, o YOLOv8 e o leitor OCR."""

    def __init__(self):
        # Carrega o modelo YOLO treinado em placas
        # Na primeira execucao pode demorar uns segundos pra inicializar
        self._yolo = YOLO(MODELO_YOLO)

        # Leitor OCR - carrega o modelo uma vez so.
        # Na primeira vez baixa uns ~64MB de modelos pra ~/.EasyOCR/
        self._reader = easyocr.Reader(["en"], gpu=USAR_GPU_OCR)

        # Camera
        self._cap = cv2.VideoCapture(CAMERA_INDEX)

    # -------------------------------------------------------------------------
    def ler_frame(self):
        """Le um frame da camera. Retorna None se falhar."""
        ret, frame = self._cap.read()
        if not ret:
            return None
        if FLIP_FRAME:
            frame = cv2.flip(frame, 1)
        return frame

    # -------------------------------------------------------------------------
    def detectar_placas(self, frame):
        """
        Retorna lista de tuplas (placa_texto, bbox) para cada placa valida
        encontrada no frame. bbox = (x, y, w, h) pra desenhar depois.
        """
        # verbose=False evita o YOLO printar log no terminal a cada frame
        resultados_yolo = self._yolo(frame, conf=CONFIANCA_MINIMA, verbose=False)

        resultados = []
        for r in resultados_yolo:
            # r.boxes contem todas as deteccoes acima do threshold de confianca
            for box in r.boxes:
                # Coordenadas do bounding box em (x1, y1, x2, y2)
                x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
                w, h = x2 - x1, y2 - y1

                # Recorta a placa pra mandar pro OCR
                roi = frame[y1:y2, x1:x2]
                if roi.size == 0:
                    continue

                # OCR na regiao recortada
                textos = self._reader.readtext(roi, detail=0)
                placa  = self._limpar(textos)

                # So aceita se o texto bater com o formato BR
                if PADRAO_PLACA.match(placa):
                    resultados.append((placa, (x1, y1, w, h)))

        return resultados

    # -------------------------------------------------------------------------
    def liberar(self):
        """Fecha a camera e destroi as janelas."""
        self._cap.release()
        cv2.destroyAllWindows()

    # -------------------------------------------------------------------------
    @staticmethod
    def _limpar(textos: list[str]) -> str:
        """Junta as leituras do OCR e mantem so letras/numeros maiusculos."""
        bruto = "".join(textos).upper()
        return re.sub(r"[^A-Z0-9]", "", bruto)