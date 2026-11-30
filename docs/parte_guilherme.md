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
