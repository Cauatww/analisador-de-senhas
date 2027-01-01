"""Testes do analisador. Uso: python -m unittest"""

import unittest

from analisador import analisar, eh_comum, tem_sequencia


class TesteAnalisador(unittest.TestCase):
    def test_senhas_fracas(self):
        for senha in ("", "abc", "Senha123!", "s3nh@2026", "aaaaaaaaaaaaaaaaaaaa"):
            with self.subTest(senha=senha):
                self.assertEqual(analisar(senha)[0], "FRACA")

    def test_senha_media_por_tamanho(self):
        self.assertEqual(analisar("gatoLuaPedra")[0], "MÉDIA")

    def test_senha_longa_com_sequencia_e_media(self):
        self.assertEqual(analisar("janela-verde-rio-1234")[0], "MÉDIA")

    def test_frase_longa_e_forte(self):
        self.assertEqual(analisar("janela-verde-rio-tambor"), ("FORTE", []))

    def test_disfarces_de_senha_comum(self):
        for senha in ("P@ssw0rd", "senha@123", "s3nh@2026"):
            with self.subTest(senha=senha):
                self.assertTrue(eh_comum(senha))
        self.assertFalse(eh_comum("tambor"))

    def test_sequencias(self):
        self.assertTrue(tem_sequencia("xx4321xx"))
        self.assertTrue(tem_sequencia("QWERty"))
        self.assertFalse(tem_sequencia("abc-123"))


if __name__ == "__main__":
    unittest.main()
