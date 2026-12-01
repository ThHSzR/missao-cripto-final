# SecureDocs/TechSecure — Missão 4: criptografia assimétrica

**Rascunho para revisão coletiva.** As seções técnicas, as implementações didáticas, a integração e a comparação com biblioteca estão presentes. A introdução de Nicole, a unidade textual, as referências e a formatação ainda precisam de revisão antes da entrega do grupo. Este documento não descreve um sistema SecureDocs operacional.

## 1. Introdução — Nicole (rascunho para revisão)

No cenário proposto, o SecureDocs transmite informações sigilosas sem proteção suficiente. Alice precisa enviar um documento a Bob pela rede controlada por Mallory, embora não tenham compartilhado uma chave secreta. A Missão 4 estuda como a criptografia assimétrica pode contribuir para a distribuição de um segredo e quais condições adicionais são necessárias para comunicação segura.

**Pendente — Nicole:** revisar contexto, objetivos, escopo e formatação final conforme orientações da disciplina.

{{PARTE_GUILHERME}}

{{PARTE_THIAGO}}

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

{{CODIGO_RSA}}

## Apêndice B — Demonstração isolada: demo_thiago.py

{{CODIGO_DEMO}}

## Apêndice C — Geração de chaves implementada por Guilherme: keygen.py

{{CODIGO_KEYGEN}}

## Apêndice D — Demonstração integrada: main.py

{{CODIGO_MAIN}}

## Apêndice E — Testes de integração: test_rsa.py

{{CODIGO_TESTES_INTEGRACAO}}

## Apêndice F — Implementação com biblioteca real por Marini: rsa_library.py

{{CODIGO_RSA_LIBRARY}}
