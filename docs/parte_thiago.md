# Parte de Thiago — cifragem e decifragem RSA

## 1. Lugar desta etapa no SecureDocs

Alice quer enviar informação confidencial a Bob sem conhecer previamente uma chave secreta dele. Depois de obter **uma chave pública autêntica de Bob**, Alice pode usar um esquema RSA adequado para proteger um segredo curto; Bob usa a chave privada correspondente para recuperá-lo. A operação matemática é o foco desta implementação. Ela, por si só, não autentica a chave pública e não resolve a troca de documentos reais.

## 2. Entradas e pré-condições

O gerador de chaves fornece a Alice `(e, n)` e a Bob `(d, n)`, com `n=pq` para primos distintos `p` e `q`. Na construção didática, `φ(n)=(p−1)(q−1)` e `e·d ≡ 1 (mod φ(n))`. Assim, existe inteiro `k` tal que `ed=1+kφ(n)`.

Antes de cifrar, uma mensagem deve virar um **representante inteiro** `m` em `0 ≤ m < n`. A cifra `c` também estará nesse intervalo. A implementação rejeita valores fora dele em vez de reduzi-los silenciosamente módulo `n`, pois isso perderia a distinção entre mensagens originais. Os expoentes e o módulo são inteiros positivos, com `n > 1`.

## 3. Cifragem

Com a chave pública `(e, n)`, Alice calcula:

```text
c = m^e mod n
```

O resultado `c` é o representante cifrado. Em Python, `pow(m, e, n)` realiza a exponenciação modular sem construir `m^e` inteiro antes da redução. Passos: obter a chave pública autenticada; codificar o dado como `m`; verificar `0 ≤ m < n`; calcular `c`; transmitir `c`.

## 4. Decifragem

Com a chave privada `(d, n)`, Bob verifica `0 ≤ c < n` e calcula:

```text
m = c^d mod n
```

`pow(c, d, n)` recupera o representante original se o par de chaves foi formado corretamente. Depois, Bob desfaz a codificação do dado. A chave privada não deve ser transmitida.

## 5. Por que a volta funciona

Da escolha de `d`, temos `ed ≡ 1 (mod φ(n))`. Para mensagens coprimas a `n`, o teorema de Euler fornece `m^φ(n) ≡ 1 (mod n)`, então `(m^e)^d = m^(ed) = m·(m^φ(n))^k ≡ m (mod n)`.

Para cobrir também mensagens que dividem `p` ou `q`, considere os dois primos separadamente. Módulo `p`, se `m ≡ 0`, a igualdade é imediata; caso contrário, o pequeno teorema de Fermat e o fato de `p−1` dividir `φ(n)` dão `m^(ed) ≡ m (mod p)`. O mesmo vale módulo `q`. Pelo teorema chinês dos restos, o resultado é congruente a `m` módulo `pq=n`. Como ambos estão em `[0,n−1]`, são iguais. Isso justifica os testes para **todos** os 3.233 representantes do exemplo, não só para um caso coprimo.

## 6. Exemplo numérico completo

Escolhem-se `p=61`, `q=53`. Logo, `n=61·53=3233` e `φ(n)=60·52=3120`. Escolhe-se `e=17`, que é coprimo a 3120. O inverso é `d=2753`, pois `17·2753=46801=1+15·3120`. A chave pública é `(17,3233)`; a privada, `(2753,3233)`.

Para `m=65`: `c=65^17 mod 3233=2790`. Bob calcula `2790^2753 mod 3233=65`. Esses números são pequenos de propósito e **não têm segurança prática**.

## 7. Como o código representa texto

`cifrar_texto` codifica uma string em UTF-8, transforma cada byte em um inteiro de 0 a 255 e aplica `cifrar` separadamente. Por isso exige `n>255` e retorna uma lista de inteiros, mantendo a ordem e os limites entre bytes. `decifrar_texto` aplica `decifrar`, verifica que cada resultado cabe em um byte e decodifica UTF-8. Uma sequência que não forma UTF-8 válido gera erro.

Essa representação é **apenas uma demonstração**. Cifrar bytes isolados com RSA sem padding repete a mesma cifra para o mesmo byte e permite análise de padrões. Ela não oferece confidencialidade adequada para texto ou documentos.

## 8. Relação com o cenário de Mallory

Se Alice recebe uma chave pública sem verificar a identidade de Bob, Mallory pode substituí-la pela própria chave e decifrar a mensagem. Portanto, a comunicação segura exige **autenticar a chave pública** por um mecanismo confiável. Além disso, cifragem RSA não prova quem enviou a mensagem e não garante, isoladamente, integridade ou não repúdio. Essas propriedades exigem mecanismos adicionais e gerenciamento de chaves.

Em aplicações reais, a primitiva RSA é usada dentro de um esquema definido, como RSA-OAEP para um segredo curto, e documentos são protegidos por criptografia simétrica autenticada. Assinaturas digitais têm esquema e chaves próprios. A comparação prática pertence à parte de Marini; nada disso está implementado neste módulo.

## 9. Implementação e teste

O código integral está em `rsa.py`. `demo_thiago.py` usa as chaves fixas do exemplo, sem fingir que `keygen.py` esteja pronto. `tests/test_rsa_thiago.py` verifica o vetor `65→2790→65`, todos os representantes de `0` a `3232`, limites, entradas malformadas e ida/volta de texto UTF-8. Execute:

```powershell
python demo_thiago.py
python -m unittest discover -s tests -v
```

## Referência

Moriarty, K. et al. *PKCS #1: RSA Cryptography Specifications Version 2.2*. RFC 8017, 2016. Seções 3, 5.1 e 7.1. https://www.rfc-editor.org/rfc/rfc8017.html. A seção 5 define as primitivas sobre inteiros; a seção 7.1 define RSAES-OAEP. O enunciado da Missão 4 foi fornecido pela disciplina no arquivo `4_M_PBL_Assimetrica.pdf`.
