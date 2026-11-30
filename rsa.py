"""Primitivas RSA didáticas, sem padding e sem segurança para uso real.

As chaves são pares (expoente, módulo): pública (e, n), privada (d, n).
Este módulo não gera nem autentica chaves. Ele recebe chaves já obtidas.
"""

from collections.abc import Sequence

Chave = tuple[int, int]


def _validar_chave(chave: Chave) -> tuple[int, int]:
    if not isinstance(chave, tuple) or len(chave) != 2:
        raise TypeError("a chave deve ser uma tupla (expoente, módulo)")
    expoente, modulo = chave
    if any(type(valor) is not int for valor in chave):
        raise TypeError("expoente e módulo devem ser inteiros")
    if expoente <= 0 or modulo <= 1:
        raise ValueError("expoente deve ser positivo e módulo maior que 1")
    return expoente, modulo


def _validar_representante(valor: int, modulo: int, nome: str) -> None:
    if type(valor) is not int:
        raise TypeError(f"{nome} deve ser um inteiro")
    if not 0 <= valor < modulo:
        raise ValueError(f"{nome} deve estar no intervalo [0, n-1]")


def cifrar(mensagem: int, chave_publica: Chave) -> int:
    """Calcula c = m^e mod n para um representante inteiro 0 <= m < n."""
    expoente, modulo = _validar_chave(chave_publica)
    _validar_representante(mensagem, modulo, "mensagem")
    return pow(mensagem, expoente, modulo)


def decifrar(cifra: int, chave_privada: Chave) -> int:
    """Calcula m = c^d mod n para um representante inteiro 0 <= c < n."""
    expoente, modulo = _validar_chave(chave_privada)
    _validar_representante(cifra, modulo, "cifra")
    return pow(cifra, expoente, modulo)


def cifrar_texto(texto: str, chave_publica: Chave) -> list[int]:
    """Cifra cada byte UTF-8 separadamente; somente para demonstração.

    Exige n > 255. A lista de inteiros preserva as fronteiras de cada byte.
    Não use esta codificação para documentos ou comunicação reais.
    """
    _, modulo = _validar_chave(chave_publica)
    if modulo <= 255:
        raise ValueError("o módulo deve ser maior que 255 para codificar bytes")
    if not isinstance(texto, str):
        raise TypeError("texto deve ser uma string")
    return [cifrar(byte, chave_publica) for byte in texto.encode("utf-8")]


def decifrar_texto(cifras: Sequence[int], chave_privada: Chave) -> str:
    """Recupera bytes UTF-8 de cifras produzidas por cifrar_texto."""
    _, modulo = _validar_chave(chave_privada)
    if modulo <= 255:
        raise ValueError("o módulo deve ser maior que 255 para codificar bytes")
    if isinstance(cifras, (str, bytes)) or not isinstance(cifras, Sequence):
        raise TypeError("cifras deve ser uma sequência de inteiros")
    bytes_decifrados = []
    for cifra in cifras:
        byte = decifrar(cifra, chave_privada)
        if byte > 255:
            raise ValueError("a cifra não representa um byte válido")
        bytes_decifrados.append(byte)
    return bytes(bytes_decifrados).decode("utf-8")
