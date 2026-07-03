# =============================================================================
# Mock em memoria do banco. Mesma interface do db.py.
# Usado quando USAR_BANCO=False no config.py - permite testar toda a
# logica de entrada/saida/log sem precisar do Postgres rodando.
# =============================================================================

from datetime import datetime


# "Tabelas" em memoria
_professores = {
    "ABC1D23": {"id": 1, "nome": "Prof. Fabio Marques",   "placa": "ABC1D23"},
    "XYZ9K88": {"id": 2, "nome": "Prof. Joao Silva",      "placa": "XYZ9K88"},
    "QRS4L56": {"id": 3, "nome": "Profa. Maria Oliveira", "placa": "QRS4L56"},
}

_garagem: dict[str, dict] = {}   # placa -> {nome, placa, datahora}
_log:     list[dict]      = []   # historico de eventos


# -----------------------------------------------------------------------------
# Professores
# -----------------------------------------------------------------------------
def consultar_professor(placa: str) -> dict | None:
    return _professores.get(placa)


# -----------------------------------------------------------------------------
# Garagem
# -----------------------------------------------------------------------------
def consultar_garagem(placa: str) -> dict | None:
    return _garagem.get(placa)


def adicionar_garagem(nome: str, placa: str, datahora: datetime) -> None:
    _garagem[placa] = {"nome": nome, "placa": placa, "datahora": datahora}


def remover_garagem(placa: str) -> None:
    _garagem.pop(placa, None)


# -----------------------------------------------------------------------------
# Log
# -----------------------------------------------------------------------------
def registrar_log(nome: str, placa: str, datahora: datetime, entrada_saida: str) -> None:
    _log.append({
        "nome":          nome,
        "placa":         placa,
        "datahora":      datahora,
        "entrada_saida": entrada_saida,
    })