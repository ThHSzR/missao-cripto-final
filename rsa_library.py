"""
Implementação de RSA utilizando uma biblioteca criptográfica real (cryptography)
para comparação com a versão educacional do projeto SecureDocs — Missão 4.
"""

import platform
import time
import cryptography
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def gerar_chaves_reais(tamanho_chave: int = 2048):
    """Gera um par de chaves RSA (privada e pública) com parâmetros seguros."""
    inicio = time.perf_counter()
    chave_privada = rsa.generate_private_key(
        public_exponent=65537,
        key_size=tamanho_chave,
    )
    tempo_ms = (time.perf_counter() - inicio) * 1000
    chave_publica = chave_privada.public_key()
    return chave_privada, chave_publica, tempo_ms


def criar_padding_oaep():
    """Retorna a configuração padrão recomendada: OAEP com SHA-256 e MGF1."""
    return padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None,
    )


def cifrar_mensagem(chave_publica, mensagem: bytes) -> bytes:
    """Cifra bytes usando RSA-OAEP (SHA-256)."""
    return chave_publica.encrypt(mensagem, criar_padding_oaep())


def decifrar_mensagem(chave_privada, texto_cifrado: bytes) -> bytes:
    """Decifra bytes usando RSA-OAEP (SHA-256)."""
    return chave_privada.decrypt(texto_cifrado, criar_padding_oaep())


def exportar_chave_publica_pem(chave_publica) -> str:
    """Serializa a chave pública no formato PEM (padrão para troca/armazenamento)."""
    pem = chave_publica.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    return pem.decode("utf-8")


def executar_demonstracao():
    print("=== Ambiente de Execução ===")
    print(f"Python: {platform.python_version()} | SO: {platform.system()}")
    print(f"Biblioteca cryptography: {cryptography.__version__}\n")

    # 1. Geração de chaves (2048 bits, e = 65537)
    tamanho_chave = 2048
    chave_privada, chave_publica, tempo_geracao_ms = gerar_chaves_reais(tamanho_chave)
    print("=== 1. Geração de Chaves ===")
    print(f"Tamanho da chave: {tamanho_chave} bits | Expoente público (e): 65537")
    print(f"Tempo de geração: {tempo_geracao_ms:.2f} ms\n")

    # 2. Cifragem e decifragem com a mesma mensagem do teste didático
    mensagem_texto = "Olá, Bob!"
    mensagem_bytes = mensagem_texto.encode("utf-8")

    inicio_enc = time.perf_counter()
    cifra_1 = cifrar_mensagem(chave_publica, mensagem_bytes)
    tempo_enc_ms = (time.perf_counter() - inicio_enc) * 1000

    inicio_dec = time.perf_counter()
    recuperada_bytes = decifrar_mensagem(chave_privada, cifra_1)
    tempo_dec_ms = (time.perf_counter() - inicio_dec) * 1000
    recuperada_texto = recuperada_bytes.decode("utf-8")

    assert recuperada_texto == mensagem_texto, "Falha na recuperação da mensagem!"

    print("=== 2. Cifragem e Decifragem (RSA-OAEP + SHA-256) ===")
    print(f"Mensagem original: {mensagem_texto!r} ({len(mensagem_bytes)} bytes UTF-8)")
    print(f"Tamanho do texto cifrado: {len(cifra_1)} bytes (fixo ao módulo de 2048 bits)")
    print(f"Cifra 1 (hex, 32 bytes iniciais): {cifra_1[:32].hex()}...")
    print(f"Mensagem decifrada: {recuperada_texto!r}")
    print(f"Tempo cifragem: {tempo_enc_ms:.3f} ms | Tempo decifragem: {tempo_dec_ms:.3f} ms\n")

    # 3. Teste de aleatoriedade do padding OAEP (segurança semântica)
    cifra_2 = cifrar_mensagem(chave_publica, mensagem_bytes)
    print("=== 3. Segurança Semântica (Não Determinismo) ===")
    print(f"Cifra 2 (hex, 32 bytes iniciais): {cifra_2[:32].hex()}...")
    print(f"Mesma mensagem gerou cifras diferentes? {cifra_1 != cifra_2}")
    assert cifra_1 != cifra_2, "OAEP deveria produzir cifras diferentes!"
    assert decifrar_mensagem(chave_privada, cifra_2) == mensagem_bytes
    print()

    # 4. Teste do limite máximo de bytes da mensagem
    # Fórmula OAEP: k - 2 * hLen - 2 = 256 - 2*32 - 2 = 190 bytes
    limite_oaep = (tamanho_chave // 8) - 2 * hashes.SHA256.digest_size - 2
    print("=== 4. Limite de Tamanho de Mensagem ===")
    print(f"Limite teórico para RSA-2048 + OAEP-SHA256: {limite_oaep} bytes")

    msg_no_limite = b"A" * limite_oaep
    cifra_limite = cifrar_mensagem(chave_publica, msg_no_limite)
    assert decifrar_mensagem(chave_privada, cifra_limite) == msg_no_limite
    print(f"Teste com {limite_oaep} bytes: SUCESSO")

    msg_excedente = b"A" * (limite_oaep + 1)
    try:
        cifrar_mensagem(chave_publica, msg_excedente)
    except ValueError as erro:
        print(f"Teste com {limite_oaep + 1} bytes: REJEITADO ({type(erro).__name__}: {erro})\n")

    # 5. Teste de adulteração do texto cifrado (cenário Mallory)
    print("=== 5. Detecção de Adulteração na Cifra ===")
    cifra_adulterada = bytearray(cifra_1)
    cifra_adulterada[0] ^= 0x01  # Inverte 1 bit do primeiro byte
    try:
        decifrar_mensagem(chave_privada, bytes(cifra_adulterada))
    except ValueError as erro:
        print(f"Cifra alterada em 1 bit: REJEITADA ({type(erro).__name__}: {erro})\n")

    # 6. Exemplo de chave pública serializada em PEM
    print("=== 6. Serialização Padrão (PEM) ===")
    pem = exportar_chave_publica_pem(chave_publica)
    linhas = pem.strip().splitlines()
    print(f"{linhas[0]}\n{linhas[1]}\n...\n{linhas[-1]}")


if __name__ == "__main__":
    executar_demonstracao()