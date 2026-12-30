import sqlite3
import tempfile
import unittest
from pathlib import Path
from contextlib import closing

from auth import autenticar, cadastrar


class TestAuth(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db = Path(self.tmp.name) / "usuarios.db"
        self.senha = "Exemplo-so-para-teste-2027"

    def test_cadastro_e_autenticacao(self):
        self.assertTrue(cadastrar("aluno", self.senha, self.db))
        self.assertTrue(autenticar("aluno", self.senha, self.db))
        self.assertFalse(autenticar("aluno", "Errada-so-para-teste", self.db))

    def test_login_duplicado(self):
        self.assertTrue(cadastrar("aluno", self.senha, self.db))
        self.assertFalse(cadastrar("ALUNO", "Outra-senha-para-teste", self.db))
        self.assertTrue(autenticar("aluno", self.senha, self.db))

    def test_nao_grava_senha_em_texto_claro_e_salts_distintos(self):
        cadastrar("aluno_a", self.senha, self.db)
        cadastrar("aluno_b", self.senha, self.db)
        with closing(sqlite3.connect(self.db)) as con:
            linhas = con.execute("SELECT salt, senha_hash FROM usuarios").fetchall()
        self.assertNotEqual(linhas[0][0], linhas[1][0])
        self.assertNotEqual(linhas[0][1], linhas[1][1])
        self.assertNotIn(self.senha.encode(), self.db.read_bytes())

    def test_validacao(self):
        with self.assertRaises(ValueError):
            cadastrar("ab", self.senha, self.db)
        with self.assertRaises(ValueError):
            cadastrar("aluno", "curta", self.db)

    def test_login_desconhecido_e_entrada_sql(self):
        cadastrar("aluno", self.senha, self.db)
        self.assertFalse(autenticar("ausente", self.senha, self.db))
        self.assertFalse(autenticar("' OR 1=1 --", self.senha, self.db))


if __name__ == "__main__":
    unittest.main()
