"""
keygen.py — Geração de chaves RSA
Responsável: Guilherme Aguiar Moreira

Passos implementados:
    1. Escolha de p e q (primos distintos)
    2. Cálculo de n = p * q
    3. Cálculo de φ(n) = (p - 1) * (q - 1)
    4. Escolha de e, com 1 < e < φ(n) e mdc(e, φ(n)) = 1
    5. Determinação de d, inverso modular de e (e * d ≡ 1 mod φ(n))
"""

import random


def eh_primo(numero):
    """Verifica se um número é primo testando divisores até a raiz quadrada."""
    if numero < 2:
        return False
    if numero in (2, 3):
        return True
    if numero % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= numero:
        if numero % divisor == 0:
            return False
        divisor += 2
    return True


def mdc(a, b):
    """Máximo divisor comum pelo algoritmo de Euclides."""
    while b != 0:
        a, b = b, a % b
    return a


def euclides_estendido(a, b):
    """
    Retorna (g, x, y) tal que a*x + b*y = g = mdc(a, b).
    Usado para encontrar o inverso modular.
    """
    if b == 0:
        return a, 1, 0
    g, x1, y1 = euclides_estendido(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return g, x, y


def inverso_modular(e, phi):
    """Calcula d tal que e * d ≡ 1 (mod phi)."""
    g, x, _ = euclides_estendido(e, phi)
    if g != 1:
        raise ValueError(f"e = {e} não tem inverso módulo {phi} (mdc = {g})")
    return x % phi  # garante que d seja positivo


def escolher_e(phi):
    """Escolhe o menor e válido: 1 < e < φ(n) e mdc(e, φ(n)) = 1."""
    for e in range(3, phi, 2):
        if mdc(e, phi) == 1:
            return e
    raise ValueError("Não foi possível encontrar um e válido")


def gerar_primo(minimo=17, maximo=100):
    # mínimo 17: o menor n possível fica 17 * 19 = 323 > 255,
    # o que permite usar as funções de texto do rsa.py
    """Sorteia um número primo dentro do intervalo informado."""
    primos = [x for x in range(minimo, maximo + 1) if eh_primo(x)]
    return random.choice(primos)


def gerar_chaves(p=None, q=None, e=None, verbose=False):
    """
    Gera o par de chaves RSA.

    Parâmetros opcionais: se p, q ou e não forem informados,
    são escolhidos automaticamente.

    Retorna: ((e, n), (d, n)) -> (chave_publica, chave_privada)
    """
    # 1. Escolha de p e q
    if p is None:
        p = gerar_primo()
    if q is None:
        q = gerar_primo()
        while q == p:
            q = gerar_primo()

    if not eh_primo(p) or not eh_primo(q):
        raise ValueError("p e q precisam ser primos")
    if p == q:
        raise ValueError("p e q precisam ser diferentes")

    # 2. Cálculo de n
    n = p * q

    # 3. Cálculo de φ(n)
    phi = (p - 1) * (q - 1)

    # 4. Escolha de e
    if e is None:
        # padrão do grupo: e = 17; se não servir para este φ(n), escolhe outro
        e = 17 if (17 < phi and mdc(17, phi) == 1) else escolher_e(phi)
    if not (1 < e < phi) or mdc(e, phi) != 1:
        raise ValueError(f"e = {e} inválido: precisa de 1 < e < {phi} e mdc(e, {phi}) = 1")

    # 5. Determinação de d
    d = inverso_modular(e, phi)

    if verbose:
        print("=== Geração de chaves RSA ===")
        print(f"1. p = {p}, q = {q}")
        print(f"2. n = p * q = {p} * {q} = {n}")
        print(f"3. φ(n) = (p-1)(q-1) = {p-1} * {q-1} = {phi}")
        print(f"4. e = {e}  (mdc({e}, {phi}) = {mdc(e, phi)})")
        print(f"5. d = {d}  (verificação: {e} * {d} mod {phi} = {(e * d) % phi})")
        print(f"\nChave pública:  (e, n) = ({e}, {n})")
        print(f"Chave privada:  (d, n) = ({d}, {n})")

    return (e, n), (d, n)


if __name__ == "__main__":
    gerar_chaves(61, 53, 17, verbose=True)