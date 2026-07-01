# =============================================================================
# Camada de acesso ao banco de dados.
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


def consultar_professor(placa: str) -> dict | None:
    """
    Busca o professor dono da placa.
    Retorna dict com id, nome, departamento - ou None se nao cadastrada.
    """
    sql = """
        SELECT id, nome, departamento
        FROM professores
        WHERE placa = %s
        LIMIT 1;
    """
    with _conectar() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql, (placa,))
            row = cur.fetchone()
            return dict(row) if row else None


def registrar_entrada(placa: str, professor_id: int | None, momento: datetime) -> None:
    """
    Grava uma entrada no log da garagem.
    professor_id pode vir None quando a placa nao esta cadastrada
    (util pra auditoria de veiculos nao autorizados).
    """
    sql = """
        INSERT INTO log_entradas (placa, professor_id, data_hora)
        VALUES (%s, %s, %s);
    """
    with _conectar() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (placa, professor_id, momento))
        conn.commit()