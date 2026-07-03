# =============================================================================
# Camada de acesso ao banco de dados (PostgreSQL).
# Toda query SQL vive aqui. O restante do sistema nao sabe qual banco eh
# nem como ele responde - so consome as funcoes deste modulo.
# =============================================================================

import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime

from src.config import DB_CONFIG


def _conectar():
    """Abre uma conexao nova com o banco usando o config.py."""
    return psycopg2.connect(
        host     = DB_CONFIG["host"],
        port     = DB_CONFIG["port"],
        dbname   = DB_CONFIG["database"],
        user     = DB_CONFIG["user"],
        password = DB_CONFIG["password"],
    )


# -----------------------------------------------------------------------------
# Professores
# -----------------------------------------------------------------------------
def consultar_professor(placa: str) -> dict | None:
    """Retorna {id, nome, placa} do professor dono da placa, ou None."""
    sql = "SELECT id, nome, placa FROM professores WHERE placa = %s LIMIT 1;"
    with _conectar() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql, (placa,))
            row = cur.fetchone()
            return dict(row) if row else None


# -----------------------------------------------------------------------------
# Garagem (estado atual - quem esta dentro AGORA)
# -----------------------------------------------------------------------------
def consultar_garagem(placa: str) -> dict | None:
    """
    Verifica se a placa esta atualmente na garagem.
    Retorna {nome, placa, datahora} se estiver, None se nao estiver.
    """
    sql = "SELECT nome, placa, datahora FROM garagem WHERE placa = %s LIMIT 1;"
    with _conectar() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql, (placa,))
            row = cur.fetchone()
            return dict(row) if row else None


def adicionar_garagem(nome: str, placa: str, datahora: datetime) -> None:
    """Registra a ENTRADA de um veiculo na garagem."""
    sql = """
        INSERT INTO garagem (nome, placa, datahora)
        VALUES (%s, %s, %s);
    """
    with _conectar() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (nome, placa, datahora))
        conn.commit()


def remover_garagem(placa: str) -> None:
    """Remove um veiculo da garagem (SAIDA)."""
    sql = "DELETE FROM garagem WHERE placa = %s;"
    with _conectar() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (placa,))
        conn.commit()


# -----------------------------------------------------------------------------
# Log (historico de eventos)
# -----------------------------------------------------------------------------
def registrar_log(nome: str, placa: str, datahora: datetime, entrada_saida: str) -> None:
    """
    Grava um evento no log historico.
    entrada_saida: 'entrada' ou 'saida'
    """
    sql = """
        INSERT INTO log (nome, placa, datahora, entrada_saida)
        VALUES (%s, %s, %s, %s);
    """
    with _conectar() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (nome, placa, datahora, entrada_saida))
        conn.commit()