"""Cadastro local educacional; senhas nunca são gravadas em texto claro."""
import hashlib
import hmac
import secrets
import sqlite3
from pathlib import Path
from contextlib import closing

DB = Path(__file__).resolve().parent / "Relatorios" / "usuarios.db"


def _derivar(senha: str, salt: bytes) -> bytes:
    # Configuração scrypt recomendada pela OWASP: N=2**15, r=8, p=3.
    return hashlib.scrypt(senha.encode("utf-8"), salt=salt, n=2**15,
                          r=8, p=3, dklen=32, maxmem=64*1024*1024)


def _abrir(db: Path):
    db = Path(db)
    db.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(db)


def _criar(con):
    con.execute("""CREATE TABLE IF NOT EXISTS usuarios (
        login TEXT PRIMARY KEY COLLATE NOCASE, salt BLOB NOT NULL,
        senha_hash BLOB NOT NULL)""")


def cadastrar(login: str, senha: str, db: Path = DB) -> bool:
    login = (login or "").strip()
    if not 3 <= len(login) <= 64:
        raise ValueError("O login deve ter de 3 a 64 caracteres.")
    if not 12 <= len(senha or "") <= 128:
        raise ValueError("A senha deve ter de 12 a 128 caracteres.")
    salt = secrets.token_bytes(16)
    senha_hash = _derivar(senha, salt)
    with closing(_abrir(db)) as con, con:
        _criar(con)
        try:
            con.execute("INSERT INTO usuarios VALUES (?, ?, ?)",
                        (login, salt, senha_hash))
        except sqlite3.IntegrityError:
            return False
    return True


def autenticar(login: str, senha: str, db: Path = DB) -> bool:
    login = (login or "").strip()
    if not 3 <= len(login) <= 64 or not 12 <= len(senha or "") <= 128:
        return False
    with closing(_abrir(db)) as con, con:
        _criar(con)
        registro = con.execute("SELECT salt, senha_hash FROM usuarios WHERE login = ?",
                               (login,)).fetchone()
    # Executa a derivação também para logins desconhecidos.
    salt, esperado = registro if registro else (bytes(16), bytes(32))
    valido = hmac.compare_digest(_derivar(senha, salt), esperado)
    return registro is not None and valido
