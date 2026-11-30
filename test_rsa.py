"""Testes de integração entre a geração de chaves e o RSA didático."""

import unittest

from keygen import gerar_chaves
from rsa import cifrar, cifrar_texto, decifrar, decifrar_texto


class RSAIntegracaoTest(unittest.TestCase):
    def setUp(self):
        self.publica, self.privada = gerar_chaves(61, 53, 17)

    def test_vetor_de_referencia_com_chaves_geradas(self):
        self.assertEqual(self.publica, (17, 3233))
        self.assertEqual(self.privada, (2753, 3233))
        cifra = cifrar(65, self.publica)
        self.assertEqual(cifra, 2790)
        self.assertEqual(decifrar(cifra, self.privada), 65)

    def test_texto_utf8_com_outro_par_de_chaves(self):
        publica, privada = gerar_chaves(17, 19)
        for texto in ("", "Olá, Bob! 🔒"):
            with self.subTest(texto=texto):
                cifras = cifrar_texto(texto, publica)
                self.assertEqual(len(cifras), len(texto.encode("utf-8")))
                self.assertEqual(decifrar_texto(cifras, privada), texto)

    def test_limites_e_multiplos_dos_primos(self):
        modulo = self.publica[1]
        for mensagem in (0, 1, 53, 61, modulo - 1):
            with self.subTest(mensagem=mensagem):
                cifra = cifrar(mensagem, self.publica)
                self.assertEqual(decifrar(cifra, self.privada), mensagem)

    def test_rejeita_mensagem_fora_do_intervalo(self):
        modulo = self.publica[1]
        for mensagem in (-1, modulo):
            with self.subTest(mensagem=mensagem):
                with self.assertRaises(ValueError):
                    cifrar(mensagem, self.publica)

    def test_rejeita_primos_iguais(self):
        with self.assertRaises(ValueError):
            gerar_chaves(61, 61, 17)


if __name__ == "__main__":
    unittest.main()
