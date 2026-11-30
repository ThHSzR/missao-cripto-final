# SecureDocs/TechSecure — Missão 4: criptografia assimétrica

**Rascunho parcial do documento escrito.** A seção de Thiago e a implementação de `rsa.py` estão concluídas; as seções atribuídas aos demais integrantes requerem autoria, experimentos e revisão antes da entrega do grupo. Este documento não descreve um sistema SecureDocs operacional.

## 1. Introdução — Nicole (rascunho para revisão)

No cenário proposto, o SecureDocs transmite informações sigilosas sem proteção suficiente. Alice precisa enviar um documento a Bob pela rede controlada por Mallory, embora não tenham compartilhado uma chave secreta. A Missão 4 estuda como a criptografia assimétrica pode contribuir para a distribuição de um segredo e quais condições adicionais são necessárias para comunicação segura.

**Pendente — Nicole:** revisar contexto, objetivos, escopo e formatação final conforme orientações da disciplina.

## 2. Referencial teórico e geração de chaves — Guilherme (estrutura pendente)

O RSA educacional começa por dois primos distintos `p` e `q`, forma `n=pq` e calcula `φ(n)=(p−1)(q−1)`. Escolhe `e` coprimo a `φ(n)` e encontra `d` tal que `ed ≡ 1 (mod φ(n))`. A chave pública é `(e,n)` e a privada é `(d,n)`. Na demonstração usa-se `p=61`, `q=53`, `n=3233`, `φ(n)=3120`, `e=17`, `d=2753`.

**Pendente — Guilherme:** apresentar escolha/validação de primos, algoritmo de Euclides para `mdc(e,φ(n))`, Euclides estendido ou equivalente para o inverso `d`, justificativa formal e implementação/testes de `keygen.py`. A descrição acima apenas estabelece a interface necessária para a parte seguinte.

## 3. Cifragem e decifragem RSA — Thiago (concluída)

### 3.1. Lugar desta etapa no SecureDocs

Alice quer enviar informação confidencial a Bob sem conhecer previamente uma chave secreta dele. Depois de obter **uma chave pública autêntica de Bob**, Alice pode usar um esquema RSA adequado para proteger um segredo curto; Bob usa a chave privada correspondente para recuperá-lo. A operação matemática é o foco desta implementação. Ela, por si só, não autentica a chave pública e não resolve a troca de documentos reais.

### 3.2. Entradas e pré-condições

O gerador de chaves fornece a Alice `(e, n)` e a Bob `(d, n)`, com `n=pq` para primos distintos `p` e `q`. Na construção didática, `φ(n)=(p−1)(q−1)` e `e·d ≡ 1 (mod φ(n))`. Assim, existe inteiro `k` tal que `ed=1+kφ(n)`.

Antes de cifrar, uma mensagem deve virar um **representante inteiro** `m` em `0 ≤ m < n`. A cifra `c` também estará nesse intervalo. A implementação rejeita valores fora dele em vez de reduzi-los silenciosamente módulo `n`, pois isso perderia a distinção entre mensagens originais. Os expoentes e o módulo são inteiros positivos, com `n > 1`.

### 3.3. Cifragem

Com a chave pública `(e, n)`, Alice calcula:

```text
c = m^e mod n
```

O resultado `c` é o representante cifrado. Em Python, `pow(m, e, n)` realiza a exponenciação modular sem construir `m^e` inteiro antes da redução. Passos: obter a chave pública autenticada; codificar o dado como `m`; verificar `0 ≤ m < n`; calcular `c`; transmitir `c`.

### 3.4. Decifragem

Com a chave privada `(d, n)`, Bob verifica `0 ≤ c < n` e calcula:

```text
m = c^d mod n
```

`pow(c, d, n)` recupera o representante original se o par de chaves foi formado corretamente. Depois, Bob desfaz a codificação do dado. A chave privada não deve ser transmitida.

### 3.5. Por que a volta funciona

Da escolha de `d`, temos `ed ≡ 1 (mod φ(n))`. Para mensagens coprimas a `n`, o teorema de Euler fornece `m^φ(n) ≡ 1 (mod n)`, então `(m^e)^d = m^(ed) = m·(m^φ(n))^k ≡ m (mod n)`.

Para cobrir também mensagens que dividem `p` ou `q`, considere os dois primos separadamente. Módulo `p`, se `m ≡ 0`, a igualdade é imediata; caso contrário, o pequeno teorema de Fermat e o fato de `p−1` dividir `φ(n)` dão `m^(ed) ≡ m (mod p)`. O mesmo vale módulo `q`. Pelo teorema chinês dos restos, o resultado é congruente a `m` módulo `pq=n`. Como ambos estão em `[0,n−1]`, são iguais. Isso justifica os testes para **todos** os 3.233 representantes do exemplo, não só para um caso coprimo.

### 3.6. Exemplo numérico completo

Escolhem-se `p=61`, `q=53`. Logo, `n=61·53=3233` e `φ(n)=60·52=3120`. Escolhe-se `e=17`, que é coprimo a 3120. O inverso é `d=2753`, pois `17·2753=46801=1+15·3120`. A chave pública é `(17,3233)`; a privada, `(2753,3233)`.

Para `m=65`: `c=65^17 mod 3233=2790`. Bob calcula `2790^2753 mod 3233=65`. Esses números são pequenos de propósito e **não têm segurança prática**.

### 3.7. Como o código representa texto

`cifrar_texto` codifica uma string em UTF-8, transforma cada byte em um inteiro de 0 a 255 e aplica `cifrar` separadamente. Por isso exige `n>255` e retorna uma lista de inteiros, mantendo a ordem e os limites entre bytes. `decifrar_texto` aplica `decifrar`, verifica que cada resultado cabe em um byte e decodifica UTF-8. Uma sequência que não forma UTF-8 válido gera erro.

Essa representação é **apenas uma demonstração**. Cifrar bytes isolados com RSA sem padding repete a mesma cifra para o mesmo byte e permite análise de padrões. Ela não oferece confidencialidade adequada para texto ou documentos.

### 3.8. Relação com o cenário de Mallory

Se Alice recebe uma chave pública sem verificar a identidade de Bob, Mallory pode substituí-la pela própria chave e decifrar a mensagem. Portanto, a comunicação segura exige **autenticar a chave pública** por um mecanismo confiável. Além disso, cifragem RSA não prova quem enviou a mensagem e não garante, isoladamente, integridade ou não repúdio. Essas propriedades exigem mecanismos adicionais e gerenciamento de chaves.

Em aplicações reais, a primitiva RSA é usada dentro de um esquema definido, como RSA-OAEP para um segredo curto, e documentos são protegidos por criptografia simétrica autenticada. Assinaturas digitais têm esquema e chaves próprios. A comparação prática pertence à parte de Marini; nada disso está implementado neste módulo.

### 3.9. Implementação e teste

O código integral está em `rsa.py`. `demo_thiago.py` usa as chaves fixas do exemplo, sem fingir que `keygen.py` esteja pronto. `tests/test_rsa_thiago.py` verifica o vetor `65→2790→65`, todos os representantes de `0` a `3232`, limites, entradas malformadas e ida/volta de texto UTF-8. Execute:

```powershell
python demo_thiago.py
python -m unittest discover -s tests -v
```

### 3.10. Referência

Moriarty, K. et al. *PKCS #1: RSA Cryptography Specifications Version 2.2*. RFC 8017, 2016. Seções 3, 5.1 e 7.1. https://www.rfc-editor.org/rfc/rfc8017.html. A seção 5 define as primitivas sobre inteiros; a seção 7.1 define RSAES-OAEP. O enunciado da Missão 4 foi fornecido pela disciplina no arquivo `4_M_PBL_Assimetrica.pdf`.


## 4. Documentação do código, resultados e integração — Mateus (estrutura pendente)

Arquivos atuais: `rsa.py` (primitivas funcionais), `demo_thiago.py` (exemplo com chaves fixas), `tests/test_rsa_thiago.py` (11 testes locais); `keygen.py`, `main.py`, `test_rsa.py` e `rsa_library.py` ainda são esqueletos. A demonstração de Thiago produz `m=65`, `c=2790`, `m recuperada=65`. O teste percorre os 3.233 representantes inteiros do módulo do exemplo.

**Pendente — Mateus:** integrar a geração de chaves, organizar a execução conjunta, realizar testes de ponta a ponta, registrar ambiente e resultados finais. Os números acima são da parte isolada de Thiago, não de uma integração do grupo.

## 5. Comparação com biblioteca real — Marini (estrutura pendente)

Comparar, após implementação, o RSA de livro-texto com um esquema de biblioteca criptográfica mantida, como RSA-OAEP com chaves adequadas. Registrar biblioteca e versão, codificação, padding, tamanho de chave, limites de mensagem, erros e resultados de testes. A medição de desempenho, se feita, exige condições comparáveis e registro do método. A API didática por byte não é equivalente a RSA-OAEP.

**Pendente — Marini:** implementar `rsa_library.py`, executar a comparação e redigir a análise. Não há resultados de biblioteca neste relatório.

## 6. Conclusão — Marini (provisória)

A parte implementada demonstra a reversibilidade matemática da cifragem RSA no exemplo de números pequenos. Isso não estabelece confidencialidade prática no SecureDocs. Para o cenário de Mallory, a autenticidade da chave pública é essencial; proteção de documentos reais também exige mecanismos adicionais. A conclusão final depende da comparação com biblioteca e da integração ainda pendentes.

## 7. Referências bibliográficas — lista inicial a completar

MORIARTY, K. et al. *PKCS #1: RSA Cryptography Specifications Version 2.2*. RFC 8017, 2016. Disponível em: https://www.rfc-editor.org/rfc/rfc8017.html. Acesso em: 30 nov. 2026.

TECHSECURE/SECUREDOCS. *Missão 4 — O problema da distribuição de chaves*. Enunciado `4_M_PBL_Assimetrica.pdf`, material fornecido pela disciplina, sem dados editoriais informados.

**Pendente — Marini/equipe:** ampliar as referências realmente usadas e uniformizar o formato exigido pelo curso.

## Apêndice A — Código completo implementado por Thiago: rsa.py

```python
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
```

## Apêndice B — Demonstração isolada: demo_thiago.py

```python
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
```
