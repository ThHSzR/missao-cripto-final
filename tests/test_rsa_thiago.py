"""Testes de regressão da implementação de cifragem/decifragem de Thiago."""

import unittest

from rsa import cifrar, cifrar_texto, decifrar, decifrar_texto


PUBLICA = (17, 3233)
PRIVADA = (2753, 3233)


class RSATest(unittest.TestCase):
    def test_vetor_numerico_conhecido(self):
        self.assertEqual(cifrar(65, PUBLICA), 2790)
        self.assertEqual(decifrar(2790, PRIVADA), 65)

    def test_limites_do_intervalo(self):
        for mensagem in (0, 1, 3232):
            with self.subTest(mensagem=mensagem):
                self.assertEqual(decifrar(cifrar(mensagem, PUBLICA), PRIVADA), mensagem)

    def test_todos_os_representantes_do_exemplo(self):
        for mensagem in range(3233):
            self.assertEqual(decifrar(cifrar(mensagem, PUBLICA), PRIVADA), mensagem)

    def test_rejeita_representantes_fora_do_intervalo(self):
        for valor in (-1, 3233):
            with self.subTest(valor=valor):
                with self.assertRaises(ValueError):
                    cifrar(valor, PUBLICA)
                with self.assertRaises(ValueError):
                    decifrar(valor, PRIVADA)

    def test_rejeita_tipo_invalido(self):
        for valor in (True, 1.5, "65"):
            with self.subTest(valor=valor):
                with self.assertRaises(TypeError):
                    cifrar(valor, PUBLICA)

    def test_rejeita_chave_invalida(self):
        for chave in ((0, 3233), (17, 1), (True, 3233), [17, 3233]):
            with self.subTest(chave=chave):
                with self.assertRaises((TypeError, ValueError)):
                    cifrar(65, chave)

    def test_texto_utf8_e_vazio(self):
        for texto in ("", "Olá, Bob!", "🔒"):
            with self.subTest(texto=texto):
                self.assertEqual(decifrar_texto(cifrar_texto(texto, PUBLICA), PRIVADA), texto)

    def test_modulo_insuficiente_para_bytes(self):
        with self.assertRaises(ValueError):
            cifrar_texto("A", (3, 255))

    def test_rejeita_byte_decifrado_invalido(self):
        with self.assertRaises(ValueError):
            decifrar_texto([256], (1, 3233))

    def test_rejeita_utf8_invalido(self):
        with self.assertRaises(UnicodeDecodeError):
            decifrar_texto([255], (1, 3233))

    def test_cifragem_didatica_e_deterministica(self):
        self.assertEqual(cifrar(65, PUBLICA), cifrar(65, PUBLICA))


if __name__ == "__main__":
    unittest.main()
