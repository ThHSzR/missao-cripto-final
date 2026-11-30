"""Demonstra a geração de chaves e a ida e volta com o RSA didático."""

from keygen import gerar_chaves
from rsa import cifrar, cifrar_texto, decifrar, decifrar_texto


def main() -> None:
    publica, privada = gerar_chaves(61, 53, 17, verbose=True)
    print("\n=== Cifragem e decifragem ===")

    mensagem = 65
    cifra = cifrar(mensagem, publica)
    recuperada = decifrar(cifra, privada)
    print(f"m={mensagem} → c={cifra} → m recuperada={recuperada}")

    texto = "Olá, Bob!"
    cifras = cifrar_texto(texto, publica)
    texto_recuperado = decifrar_texto(cifras, privada)
    print(f"Texto original: {texto}")
    print(f"Cifras por byte UTF-8: {cifras}")
    print(f"Texto recuperado: {texto_recuperado}")

    if (recuperada, texto_recuperado) != (mensagem, texto):
        raise RuntimeError("A decifragem não recuperou as mensagens originais.")
    print("Verificação: as duas mensagens foram recuperadas.")


if __name__ == "__main__":
    main()
