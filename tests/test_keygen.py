"""Testes da geração de chaves.
Responsável: Guilherme Aguiar Moreira
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from keygen import (  # noqa: E402
    eh_primo,
    euclides_estendido,
    gerar_chaves,
    inverso_modular,
    mdc,
)
from rsa import cifrar, cifrar_texto, decifrar, decifrar_texto  # noqa: E402


class TestFuncoesAuxiliares(unittest.TestCase):
    def test_eh_primo(self):
        primos = [2, 3, 5, 7, 11, 13, 17, 53, 61, 97]
        nao_primos = [-7, 0, 1, 4, 9, 15, 21, 91, 3233]
        for numero in primos:
            self.assertTrue(eh_primo(numero), numero)
        for numero in nao_primos:
            self.assertFalse(eh_primo(numero), numero)

    def test_mdc(self):
        self.assertEqual(mdc(3120, 17), 1)
        self.assertEqual(mdc(3120, 15), 15)
        self.assertEqual(mdc(48, 18), 6)

    def test_euclides_estendido(self):
        g, x, y = euclides_estendido(17, 3120)
        self.assertEqual(g, 1)
        self.assertEqual(17 * x + 3120 * y, 1)

    def test_inverso_modular(self):
        self.assertEqual(inverso_modular(17, 3120), 2753)
        self.assertEqual((17 * 2753) % 3120, 1)

    def test_inverso_inexistente(self):
        with self.assertRaises(ValueError):
            inverso_modular(15, 3120)  # mdc(15, 3120) = 15


class TestGerarChaves(unittest.TestCase):
    def test_exemplo_do_grupo(self):
        publica, privada = gerar_chaves(61, 53, 17)
        self.assertEqual(publica, (17, 3233))
        self.assertEqual(privada, (2753, 3233))

    def test_e_padrao_e_17(self):
        publica, _ = gerar_chaves(61, 53)
        self.assertEqual(publica, (17, 3233))

    def test_p_nao_primo(self):
        with self.assertRaises(ValueError):
            gerar_chaves(60, 53, 17)

    def test_p_igual_a_q(self):
        with self.assertRaises(ValueError):
            gerar_chaves(61, 61, 17)

    def test_e_nao_coprimo(self):
        with self.assertRaises(ValueError):
            gerar_chaves(61, 53, 15)  # mdc(15, 3120) = 15

    def test_e_fora_do_intervalo(self):
        with self.assertRaises(ValueError):
            gerar_chaves(61, 53, 1)
        with self.assertRaises(ValueError):
            gerar_chaves(61, 53, 3121)


class TestIntegracaoComRsa(unittest.TestCase):
    def test_ida_e_volta_exemplo(self):
        publica, privada = gerar_chaves(61, 53, 17)
        self.assertEqual(cifrar(65, publica), 2790)
        self.assertEqual(decifrar(2790, privada), 65)

    def test_chaves_aleatorias_todas_as_mensagens(self):
        for _ in range(50):
            publica, privada = gerar_chaves()
            _, n = publica
            self.assertGreater(n, 255)
            for m in range(n):
                self.assertEqual(decifrar(cifrar(m, publica), privada), m)

    def test_texto_com_chaves_geradas(self):
        publica, privada = gerar_chaves()
        cifras = cifrar_texto("Olá, Bob!", publica)
        self.assertEqual(decifrar_texto(cifras, privada), "Olá, Bob!")


if __name__ == "__main__":
    unittest.main()