"""Demonstração executável isolada da parte de Thiago."""

from rsa import cifrar, cifrar_texto, decifrar, decifrar_texto


def main() -> None:
    # Chaves pequenas e fixas da demonstração: p=61, q=53, phi(n)=3120.
    publica = (17, 3233)
    privada = (2753, 3233)
    mensagem = 65
    cifra = cifrar(mensagem, publica)
    recuperada = decifrar(cifra, privada)
    texto = "Olá, Bob!"
    cifras_texto = cifrar_texto(texto, publica)

    print(f"m={mensagem}; c={cifra}; m recuperada={recuperada}")
    print(f"texto={texto!r}; cifras por byte={cifras_texto}")
    print(f"texto recuperado={decifrar_texto(cifras_texto, privada)!r}")


if __name__ == "__main__":
    main()
