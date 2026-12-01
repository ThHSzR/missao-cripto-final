# SecureDocs/TechSecure — Missão 4: criptografia assimétrica

**Rascunho para revisão coletiva.** As seções técnicas, as implementações didáticas, a integração e a comparação com biblioteca estão presentes. A introdução de Nicole, a unidade textual, as referências e a formatação ainda precisam de revisão antes da entrega do grupo. Este documento não descreve um sistema SecureDocs operacional.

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


## 4. Documentação do código, resultados e integração — Mateus (implementada)

O programa `main.py` chama `gerar_chaves(61, 53, 17, verbose=True)` para gerar o par de chaves. Em seguida, usa a chave pública para cifrar um inteiro e um texto e usa a chave privada para recuperar as duas entradas. O programa compara os resultados com os valores originais e termina com erro se houver divergência. Os parâmetros fixos permitem repetir a demonstração com a mesma saída.

No teste numérico, o módulo foi 3233, φ(n) foi 3120 e a geração produziu as chaves (17, 3233) e (2753, 3233). A cifragem de 65 produziu 2790, e a decifragem devolveu 65. No teste textual, “Olá, Bob!” produziu dez cifras, uma por byte UTF-8. O caractere “á” ocupa dois bytes. A decifragem reconstituiu o texto com o acento e a pontuação.

Mateus registrou a verificação em Linux com Python 3.14.4, sem dependências externas. Em nova execução local em Windows com Python 3.13.14, os cinco testes de integração e os 25 testes das suítes `tests/` passaram. Os testes de integração cobrem o vetor de referência, texto UTF-8 com outro par de chaves, valores de fronteira e múltiplos dos primos, entrada fora do intervalo e rejeição de primos iguais.

```text
python3 main.py
python3 -m unittest -v test_rsa
python3 -m unittest discover -s tests -v
```

O experimento valida a recuperação das entradas com o par gerado. Os primos pequenos e a cifragem determinística por byte restringem o exemplo à finalidade didática. No cenário do SecureDocs, Alice também precisa autenticar a chave pública de Bob antes de usá-la.

## 5. Comparação com biblioteca real — Marini (implementada)

Para contrastar a implementação didática de RSA (livro-texto) com um esquema criptográfico real, foi desenvolvido o módulo `rsa_library.py` com a biblioteca Python **`cryptography`** (versão **50.0.2**) e **RSA-OAEP** (*Optimal Asymmetric Encryption Padding*) conforme a RFC 8017. A autora registrou uma execução em Windows com Python 3.13.14. Uma nova execução em Windows com Python 3.12.14 e a mesma versão da biblioteca confirmou os comportamentos descritos abaixo; os tempos numéricos apresentados pertencem à execução original, não a um benchmark controlado.

### 5.1 Configuração e experimentos executados

A implementação real foi configurada com chaves de **2048 bits**, expoente público padrão $e = 65537$, preenchimento **OAEP** com função de geração de máscara **MGF1** e função hash **SHA-256**. Os testes utilizaram a mesma entrada textual validada na versão educacional (`"Olá, Bob!"`, 10 bytes em UTF-8), com medições de tempo registradas via `time.perf_counter()` em execução única no ambiente local, verificando quatro comportamentos críticos:

1. **Reversibilidade, codificação e tempos observados:** a mensagem em UTF-8 foi cifrada em um único bloco de **256 bytes** (tamanho fixo do módulo de 2048 bits) e decifrada integralmente como `'Olá, Bob!'`. No ambiente testado, a geração do par de chaves levou **46,48 ms**, a cifragem levou **1,193 ms** e a decifragem levou **1,569 ms**. Como o código didático opera sobre módulo de 12 bits em Python puro e a biblioteca opera sobre 2048 bits em código nativo com *padding*, esses tempos servem como registro empírico do custo prático de uma biblioteca real, e não como *benchmark* direto entre implementações equivalentes.
2. **Não determinismo observado:** a cifragem repetida de `"Olá, Bob!"` com a mesma chave pública gerou dois textos cifrados distintos (`cifra_1 != cifra_2` retornou `True`), ambos recuperando o texto original na decifragem. Isso ocorre porque o OAEP introduz aleatoriedade antes da exponenciação modular. Duas cifras distintas demonstram o comportamento do exemplo, não constituem prova de segurança semântica.
3. **Limite de tamanho da mensagem:** para RSA-2048 com OAEP-SHA256, o limite máximo de dados cifráveis em um único bloco é dado por $k - 2 \cdot hLen - 2 = 256 - 2(32) - 2 = 190\text{ bytes}$. O teste confirmou sucesso com **190 bytes** e rejeição imediata com a exceção `ValueError: Encryption failed` ao tentar cifrar **191 bytes**.
4. **Rejeição de cifra adulterada:** ao inverter 1 bit do primeiro byte do texto cifrado (simulando interferência de Mallory em trânsito), a decifragem falhou explicitamente com `ValueError: Decryption failed`, impedindo que dados corrompidos fossem aceitos silenciosamente.
5. **Serialização padronizada:** a chave pública foi exportada no formato **PEM** (`SubjectPublicKeyInfo`), padrão utilizado para intercâmbio e armazenamento em sistemas reais.

### 5.2 Tabela comparativa: RSA educacional vs. `cryptography` (RSA-OAEP)

| Critério | Implementação educacional (`keygen.py` / `rsa.py`) | Biblioteca real (`rsa_library.py` — `cryptography 50.0.2`) |
| :--- | :--- | :--- |
| **Tamanho da chave** | 12 bits no exemplo ($p=61, q=53, n=3233$); fatoração trivial. | 2048 bits nesta demonstração. |
| **Expoente público ($e$)** | Escolhido manualmente ($e = 17$). | Configurado como $e = 65537$ nesta demonstração. |
| **Codificação da entrada** | Inteiros ou cifragem independente **byte a byte** em UTF-8 (10 inteiros para `"Olá, Bob!"`). | Bloco único de `bytes` com saída fixa de 256 bytes, independente do tamanho da entrada até o limite. |
| **Padding / Aleatoriedade** | Nenhum (RSA determinístico de livro-texto). Bytes iguais sempre geram a mesma cifra. | OAEP com MGF1 e SHA-256 (probabilístico). Duas cifragens de `"Olá, Bob!"` geraram cifras totalmente distintas. |
| **Limite de mensagem** | Cada bloco (byte) deve ser menor que $n$; mensagens maiores são fatiadas byte a byte sem encadeamento seguro. | Máximo de **190 bytes** por operação (RSA-2048 + SHA-256); 191 bytes dispararam `ValueError: Encryption failed`. |
| **Tratamento de adulteração** | Alterações na cifra geram valores numéricos arbitrários (maleabilidade multiplicativa) sem erro explícito. | Alteração de 1 bit na cifra invalidou a verificação OAEP e lançou `ValueError: Decryption failed`. |
| **Troca de chaves** | Tuplas numéricas em memória `(e, n)` e `(d, n)`. | Serialização padronizada em **PEM** (`SubjectPublicKeyInfo`). |
| **Proteção contra canais laterais** | Não projetada nem testada. | Não avaliada neste experimento. |
| **Adequação ao SecureDocs** | Apenas didática; insegura contra atacante real. | Pode compor a **troca de uma chave simétrica** em uma arquitetura híbrida, com autenticação da chave pública; não cifra documentos inteiros. |

### 5.3 Implicações para a arquitetura do SecureDocs

A comparação evidencia que a API didática por byte não é equivalente ao RSA-OAEP: cifrar byte a byte sem *padding* expõe padrões de frequência e permite ataques de texto claro escolhido. Por outro lado, o limite de 190 bytes comprovado experimentalmente demonstra por que o RSA não é utilizado diretamente para cifrar contratos ou relatórios financeiros inteiros no SecureDocs. Em produção, a solução adequada é a **criptografia híbrida**: Alice gera uma chave de sessão aleatória (por exemplo, AES-256), cifra o documento com essa chave simétrica (em modo autenticado, como AES-GCM) e utiliza o **RSA-OAEP** apenas para cifrar e transportar a chave de sessão de forma segura até Bob.

## 6. Conclusão — Marini (revisão coletiva pendente)

A realização da Missão 4 permitiu compreender, na teoria e na prática, como a criptografia assimétrica responde ao problema da distribuição de chaves sem contato prévio entre Alice e Bob. A implementação educacional em Python validou o funcionamento matemático do RSA — desde a escolha dos primos, o cálculo de $n$ e $\varphi(n)$ e a determinação dos expoentes $e$ e $d$, até a reversibilidade da cifragem e decifragem.

Entretanto, a comparação experimental com a biblioteca `cryptography 50.0.2` mostrou a distância entre um protótipo didático e um esquema apropriado para aplicações reais. O RSA de livro-texto com primos pequenos e cifragem determinística byte a byte é vulnerável à fatoração trivial, análise de frequência e maleabilidade. Com RSA-OAEP e chaves de 2048 bits, a demonstração mostrou cifras diferentes para a mesma entrada, rejeição de cifra adulterada, serialização da chave pública em PEM e o limite de 190 bytes por bloco. Esses resultados explicam por que documentos do SecureDocs exigiriam uma arquitetura de **criptografia híbrida**. Os tempos de uma única execução não permitem concluir desempenho geral.

Por fim, o cenário com Mallory evidencia que o RSA isolado não resolve a autenticação. Se Mallory substituir a chave pública de Bob pela própria, Alice pode cifrar um segredo para o invasor sem perceber. Uma solução para o SecureDocs ainda precisaria de **autenticação das chaves públicas**, criptografia simétrica autenticada para documentos e **assinaturas digitais** quando houver exigência de autoria e não repúdio. Essas integrações são propostas, não funcionalidades implementadas neste repositório.

## 7. Referências bibliográficas — revisão formal pendente

BARKER, E. *Recommendation for Key Management: Part 1 – General*. NIST Special Publication 800-57 Part 1 Rev. 5. Gaithersburg: National Institute of Standards and Technology, 2020. Disponível em: https://doi.org/10.6028/NIST.SP.800-57pt1r5. Acesso em: 29 nov. 2026.

DIFFIE, W.; HELLMAN, M. New directions in cryptography. *IEEE Transactions on Information Theory*, v. 22, n. 6, p. 644–654, 1976.

MORIARTY, K. et al. *PKCS #1: RSA Cryptography Specifications Version 2.2*. RFC 8017, 2016. Disponível em: https://www.rfc-editor.org/rfc/rfc8017.html. Acesso em: 30 nov. 2026.

PYCA. *Cryptography Documentation — RSA*. Python Cryptographic Authority, 2026. Disponível em: https://cryptography.io/en/latest/hazmat/primitives/asymmetric/rsa/. Acesso em: 30 nov. 2026.

RIVEST, R. L.; SHAMIR, A.; ADLEMAN, L. A method for obtaining digital signatures and public-key cryptosystems. *Communications of the ACM*, Nova York, v. 21, n. 2, p. 120–126, fev. 1978.

STALLINGS, W. *Criptografia e segurança de redes: princípios e práticas*. 6. ed. São Paulo: Pearson Education do Brasil, 2015.

TECHSECURE/SECUREDOCS. *Missão 4 — O problema da distribuição de chaves*. Enunciado `4_M_PBL_Assimetrica.pdf`, material fornecido pela disciplina, sem dados editoriais informados.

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
```

## Apêndice D — Demonstração integrada: main.py

```python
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
```

## Apêndice E — Testes de integração: test_rsa.py

```python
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
```

## Apêndice F — Implementação com biblioteca real por Marini: rsa_library.py

```python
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
```
