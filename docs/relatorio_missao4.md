# SecureDocs/TechSecure — Missão 4: criptografia assimétrica

**Rascunho parcial do documento escrito.** A seção de Thiago e a implementação de `rsa.py` estão concluídas; as seções atribuídas aos demais integrantes requerem autoria, experimentos e revisão antes da entrega do grupo. Este documento não descreve um sistema SecureDocs operacional.

## 1. Introdução — Nicole (rascunho para revisão)

No cenário proposto, o SecureDocs transmite informações sigilosas sem proteção suficiente. Alice precisa enviar um documento a Bob pela rede controlada por Mallory, embora não tenham compartilhado uma chave secreta. A Missão 4 estuda como a criptografia assimétrica pode contribuir para a distribuição de um segredo e quais condições adicionais são necessárias para comunicação segura.

**Pendente — Nicole:** revisar contexto, objetivos, escopo e formatação final conforme orientações da disciplina.

## 2. Referencial teórico e geração de chaves — Guilherme (concluída)

### 2.1. Criptografia de chave pública

A criptografia de chave pública é chamada de assimétrica porque usa um par de chaves: uma para encriptar e outra para decriptar a mensagem. Ela foi apresentada por Whitfield Diffie e Martin Hellman, na Universidade de Stanford, em 1976, e é considerada um dos maiores avanços da história da criptografia.

Ela surgiu para resolver duas questões que a criptografia simétrica não resolvia bem: a distribuição de chaves e as assinaturas digitais. Como a chave pública pode ser divulgada para qualquer pessoa, não é preciso combinar uma chave secreta antes de começar a comunicação.

Para isso funcionar, as duas chaves precisam ter duas características. Primeiro, tem que ser computacionalmente intratável descobrir a chave de decifragem conhecendo só o algoritmo e a chave usada na cifragem. Segundo, tem que ser computacionalmente "fácil" cifrar e decifrar quando a chave correta é conhecida.

### 2.2. Funções unidirecionais

A base da criptografia de chave pública são as funções unidirecionais. Dado um x, é fácil calcular f(x), mas é intratável fazer o caminho contrário, ou seja, calcular x a partir de f(x).

Os algoritmos de chave pública usam funções unidirecionais com segredo. Isso quer dizer que o caminho de volta fica fácil para quem tem uma informação extra, que no caso é a chave privada. No RSA, a parte fácil é multiplicar dois números primos, e a parte difícil é pegar o resultado e descobrir quais primos foram multiplicados.

### 2.3. O algoritmo RSA

O RSA foi desenvolvido por Ron Rivest, Adi Shamir e Len Adleman em 1977, e o nome vem das iniciais dos três. Hoje ele é o algoritmo de chave pública mais conhecido e utilizado.

Ele é baseado em exponenciações de inteiros usando aritmética modular e trabalha com números muito grandes, por exemplo de 2048 bits. A exponenciação leva cerca de O((log n)³) operações, por isso cifrar e decifrar é rápido. Já a segurança vem da dificuldade de fatorar inteiros grandes: descobrir a chave privada a partir da chave pública exige fatorar n, o que se torna inviável para números desse tamanho.

### 2.4. Números primos

Um número primo é um inteiro maior que 1 que só é divisível por 1 e por ele mesmo. O RSA precisa de dois primos, p e q, que devem ser escolhidos ao acaso e mantidos em segredo.

Não existem métodos diretos para encontrar primos muito grandes. Na prática, sorteia-se um número aleatório e aplica-se um teste de primalidade, como o algoritmo de Miller-Rabin. Esse teste não garante que o número seja primo, mas, repetido algumas vezes, a chance de erro fica menor que 2^-80. A probabilidade de um ímpar aleatório p ser primo é de aproximadamente 2 / ln(p). Para primos de 512 bits:

```text
P(p ser primo) ≈ 2 / ln(2^512) = 2 / (512 × 0,693) ≈ 1/177
```

Ou seja, em média é preciso testar uns 177 números ímpares até achar um primo. Na nossa implementação, como os números são pequenos, testamos a primalidade dividindo o número por todos os candidatos até a raiz quadrada dele.

### 2.5. Aritmética modular

A notação a ≡ b (mod n) significa que a e b deixam o mesmo resto quando divididos por n. Por exemplo, 49 ≡ 11 (mod 19), porque 49 dividido por 19 dá resto 11. Uma propriedade muito usada no RSA é que podemos tirar o módulo antes de multiplicar, sem mudar o resultado:

```text
[(a mod n) × (b mod n)] mod n = (a × b) mod n
```

### 2.6. MDC e algoritmo de Euclides

Dois números são relativamente primos (ou coprimos) quando o máximo divisor comum entre eles é 1. Para calcular o mdc usamos o algoritmo de Euclides, que vai dividindo um número pelo outro e pegando o resto, até o resto dar zero. O último resto diferente de zero é o mdc. Exemplo com mdc(3120, 17):

```text
3120 = 17 × 183 + 9
  17 =  9 ×   1 + 8
   9 =  8 ×   1 + 1
   8 =  1 ×   8 + 0
```

O último resto diferente de zero foi 1, então mdc(3120, 17) = 1. Isso mostra que 17 e 3120 são coprimos.

### 2.7. Função phi de Euler

A função φ(n) indica quantos inteiros positivos menores que n são relativamente primos a n. Quando p é primo, todos os números abaixo dele são coprimos com ele, então φ(p) = p − 1. Com isso, se p e q são primos:

```text
φ(p × q) = φ(p) × φ(q) = (p − 1)(q − 1)
```

Exemplo: φ(21) = φ(3) × φ(7) = 2 × 6 = 12. Os 12 inteiros são {1, 2, 4, 5, 8, 10, 11, 13, 16, 17, 19, 20}.

### 2.8. Teorema de Fermat e Teorema de Euler

O Teorema de Fermat diz que, se p é primo e p não divide a, então a^(p−1) ≡ 1 (mod p). Exemplo com a = 7 e p = 19:

```text
7^2  = 49 ≡ 11 (mod 19)
7^4  ≡ 11^2 = 121 ≡ 7 (mod 19)
7^8  ≡ 7^2 = 49 ≡ 11 (mod 19)
7^16 ≡ 11^2 = 121 ≡ 7 (mod 19)
7^18 = 7^16 × 7^2 ≡ 7 × 11 = 77 ≡ 1 (mod 19)
```

O Teorema de Euler é uma generalização do de Fermat que vale para qualquer n, desde que a e n sejam relativamente primos: a^φ(n) ≡ 1 (mod n). Por exemplo, 3^4 = 81 ≡ 1 (mod 10), pois φ(10) = 4, e 2^10 = 1024 ≡ 1 (mod 11), pois φ(11) = 10. É esse teorema que garante que a decifragem devolve a mensagem original, como mostrado na seção 3.

### 2.9. Inverso modular

O inverso modular de e módulo m é um número d tal que e × d ≡ 1 (mod m). Esse inverso só existe quando mdc(e, m) = 1. Para encontrá-lo, usamos o algoritmo de Euclides estendido: ele faz as mesmas divisões do algoritmo de Euclides e depois "volta" pelas equações para escrever o 1 como uma combinação de e e m. O exemplo completo está na seção 2.14.

### 2.10. Geração das chaves RSA

A geração das chaves segue cinco passos. No final temos a chave pública KU = {e, n} e a chave privada KR = {d, n}:

```text
1. Selecionar p e q      p e q primos
2. Calcular n            n = p × q
3. Calcular φ(n)         φ(n) = (p − 1)(q − 1)
4. Selecionar e          mdc(φ(n), e) = 1 e 1 < e < φ(n)
5. Calcular d            d = e^(−1) mod φ(n)
```

Para explicar cada passo, usamos o mesmo exemplo de todo o trabalho: p = 61, q = 53 e e = 17.

### 2.11. Escolha de p e q

O primeiro passo é escolher dois números primos diferentes, p e q. Eles precisam ser escolhidos ao acaso e ficar em segredo. Em sistemas reais, esses primos têm por volta de 1024 bits cada, para que n tenha 2048 bits (cerca de 617 dígitos decimais). Além disso, p e q devem ter tamanhos um pouco diferentes, para não ficarem muito próximos da raiz de n; p − 1 e q − 1 devem ter fatores primos grandes; e mdc(p − 1, q − 1) deve ser pequeno. No nosso exemplo, escolhemos **p = 61** e **q = 53**.

### 2.12. Cálculo de n e de φ(n)

Multiplicando os dois primos, obtemos n:

```text
n = p × q = 61 × 53 = 3233
```

O n é público e aparece nas duas chaves. Toda a segurança do RSA está no fato de que, conhecendo só o n, não dá para descobrir p e q quando ele é grande. No nosso exemplo, qualquer computador fatoraria 3233 instantaneamente, e é por isso que essa versão serve apenas para estudo.

Como p e q são primos, usamos a fórmula da seção 2.7:

```text
φ(n) = (p − 1)(q − 1) = (61 − 1)(53 − 1) = 60 × 52 = 3120
```

Diferente do n, o φ(n) tem que ficar em segredo, porque quem sabe o φ(n) consegue calcular o d. Descobrir φ(n) ou d é tão difícil quanto fatorar n.

### 2.13. Escolha de e

O e é o expoente da chave pública. Ele precisa ser maior que 1 e menor que φ(n), e ser relativamente primo a φ(n), ou seja, mdc(φ(n), e) = 1. Essa segunda regra é o que garante que o e vai ter um inverso, que será o d. No exemplo, escolhemos **e = 17**. Pelo algoritmo de Euclides (seção 2.6), mdc(3120, 17) = 1, então o 17 pode ser usado. Na prática, o valor mais usado é e = 65537, por ser primo e deixar a cifragem mais rápida.

### 2.14. Determinação de d

O d é o expoente da chave privada. Ele é o inverso de e módulo φ(n), ou seja, precisamos achar um d tal que 17 × d ≡ 1 (mod 3120). Usamos o algoritmo de Euclides estendido em três passos:

```text
Passo 1 — divisões do algoritmo de Euclides:
  3120 = 17 × 183 + 9
    17 =  9 ×   1 + 8
     9 =  8 ×   1 + 1

Passo 2 — isolando os restos:
  9 = 3120 − 17 × 183
  8 = 17 − 9
  1 = 9 − 8

Passo 3 — voltando e substituindo:
  1 = 9 − 8
  1 = 9 − (17 − 9) = 2 × 9 − 17
  1 = 2 × (3120 − 17 × 183) − 17
  1 = 2 × 3120 − 17 × 367
```

Isso quer dizer que 17 × (−367) ≡ 1 (mod 3120). Como o d precisa ser positivo, somamos 3120: d = −367 + 3120 = **2753**. Conferindo: 17 × 2753 = 46801 = 15 × 3120 + 1, ou seja, o resto da divisão por 3120 é 1.

### 2.15. Chaves geradas

```text
Chave pública  KU = {e, n} = {17, 3233}    → qualquer pessoa pode conhecer
Chave privada  KR = {d, n} = {2753, 3233}  → só o dono conhece
```

Depois que as chaves são geradas, os valores de p, q e φ(n) não devem ser divulgados, já que com qualquer um deles dá para recalcular o d e quebrar a chave privada. Essas são as chaves usadas na cifragem e na decifragem da seção 3.

### 2.16. Implementação e testes: keygen.py

A geração das chaves foi implementada em Python no arquivo `keygen.py`, sem nenhuma biblioteca de criptografia. Cada função corresponde a um conceito das seções anteriores: `eh_primo` (primalidade), `mdc` (Euclides), `euclides_estendido` e `inverso_modular` (cálculo de d), `escolher_e` e `gerar_chaves`, que executa os cinco passos e devolve `((e, n), (d, n))`, o formato usado pelo `rsa.py`. Se p, q ou e não forem informados, o programa escolhe valores válidos; quando sorteia os primos, garante n > 255 para permitir as funções de texto do `rsa.py`. Executando `python keygen.py`, o programa mostra o exemplo do trabalho:

```text
1. p = 61, q = 53
2. n = p * q = 61 * 53 = 3233
3. φ(n) = (p-1)(q-1) = 60 * 52 = 3120
4. e = 17  (mdc(17, 3120) = 1)
5. d = 2753  (verificação: 17 * 2753 mod 3120 = 1)

Chave pública:  (e, n) = (17, 3233)
Chave privada:  (d, n) = (2753, 3233)
```

Os testes ficam em `tests/test_keygen.py` (14 testes). Eles verificam as funções auxiliares, se `gerar_chaves(61, 53, 17)` devolve exatamente (17, 3233) e (2753, 3233), e se o programa recusa entradas inválidas, como p não primo, p igual a q e e sem inverso. Também testam a integração com o `rsa.py`: são gerados 50 pares de chaves aleatórios e, para cada um, todas as mensagens de 0 até n − 1 são cifradas e decifradas, voltando sempre ao valor original. O código completo está no Apêndice C.

### 2.17. Referências desta seção

DIFFIE, W.; HELLMAN, M. New directions in cryptography. *IEEE Transactions on Information Theory*, v. 22, n. 6, p. 644–654, 1976.

O CRIPTOSSISTEMA RSA – Rivest, Shamir e Adleman. Material de aula (slides). Pontifícia Universidade Católica de Goiás.

RIVEST, R. L.; SHAMIR, A.; ADLEMAN, L. A method for obtaining digital signatures and public-key cryptosystems. *Communications of the ACM*, v. 21, n. 2, p. 120–126, 1978.

STALLINGS, W. *Criptografia e segurança de redes*: princípios e práticas. 6. ed. São Paulo: Pearson, 2015.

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

## Apêndice C — Geração de chaves implementada por Guilherme: keygen.py

```python
"""
keygen.py — Geração de chaves RSA (versão educacional, números pequenos)
Responsável: Guilherme

Passos implementados:
    1. Escolha de p e q (primos distintos)
    2. Cálculo de n = p * q
    3. Cálculo de φ(n) = (p - 1) * (q - 1)
    4. Escolha de e, com 1 < e < φ(n) e mdc(e, φ(n)) = 1
    5. Determinação de d, inverso modular de e (e * d ≡ 1 mod φ(n))

ATENÇÃO: implementação apenas didática. Não usar em sistemas reais.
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
    # Exemplo combinado com o grupo: p = 61, q = 53, e = 17
    gerar_chaves(61, 53, 17, verbose=True)
```
