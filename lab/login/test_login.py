"""Compara as duas versões do login. Não abre porta nem acessa a rede."""

import importlib.util
import unittest
from pathlib import Path

PASTA = Path(__file__).parent
ENTRADA_MALICIOSA = "' OR '1'='1"


class TesteDeLogin(unittest.TestCase):
    def carregar(self, versao):
        spec = importlib.util.spec_from_file_location(f"app_{versao}", PASTA / versao / "app.py")
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)
        self.addCleanup(modulo.banco.close)
        return modulo

    def tentar_login(self, modulo, email, senha):
        resposta = modulo.app.test_client().post("/login", data={"email": email, "senha": senha})
        return resposta.status_code


class UsoLegitimo(TesteDeLogin):
    def test_senha_certa_entra_nas_duas_versoes(self):
        for versao in ("antes", "depois"):
            with self.subTest(versao=versao):
                app = self.carregar(versao)
                self.assertEqual(self.tentar_login(app, "ana@lab.local", "senha-de-teste"), 200)

    def test_senha_errada_e_recusada_nas_duas_versoes(self):
        for versao in ("antes", "depois"):
            with self.subTest(versao=versao):
                app = self.carregar(versao)
                self.assertEqual(self.tentar_login(app, "ana@lab.local", "errada"), 401)


class SqlInjection(TesteDeLogin):
    def test_antes_aceita_login_sem_senha_valida(self):
        app = self.carregar("antes")
        self.assertEqual(self.tentar_login(app, ENTRADA_MALICIOSA, ENTRADA_MALICIOSA), 200)

    def test_depois_recusa_a_mesma_entrada(self):
        app = self.carregar("depois")
        self.assertEqual(self.tentar_login(app, ENTRADA_MALICIOSA, ENTRADA_MALICIOSA), 401)
        self.assertEqual(self.tentar_login(app, "ana@lab.local", ENTRADA_MALICIOSA), 401)


class SenhaGuardada(TesteDeLogin):
    def test_depois_nao_guarda_senha_em_texto_puro(self):
        banco = self.carregar("depois").banco
        (guardada,) = banco.execute("SELECT senha_hash FROM usuarios").fetchone()
        self.assertNotIn("senha-de-teste", guardada)


if __name__ == "__main__":
    unittest.main(verbosity=2)
