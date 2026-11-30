# SecureDocs/TechSecure — Missão 4: criptografia assimétrica

**Rascunho parcial do documento escrito.** A seção de Thiago e a implementação de `rsa.py` estão concluídas; as seções atribuídas aos demais integrantes requerem autoria, experimentos e revisão antes da entrega do grupo. Este documento não descreve um sistema SecureDocs operacional.

## 1. Introdução — Nicole (rascunho para revisão)

No cenário proposto, o SecureDocs transmite informações sigilosas sem proteção suficiente. Alice precisa enviar um documento a Bob pela rede controlada por Mallory, embora não tenham compartilhado uma chave secreta. A Missão 4 estuda como a criptografia assimétrica pode contribuir para a distribuição de um segredo e quais condições adicionais são necessárias para comunicação segura.

**Pendente — Nicole:** revisar contexto, objetivos, escopo e formatação final conforme orientações da disciplina.

## 2. Referencial teórico e geração de chaves — Guilherme (estrutura pendente)

O RSA educacional começa por dois primos distintos `p` e `q`, forma `n=pq` e calcula `φ(n)=(p−1)(q−1)`. Escolhe `e` coprimo a `φ(n)` e encontra `d` tal que `ed ≡ 1 (mod φ(n))`. A chave pública é `(e,n)` e a privada é `(d,n)`. Na demonstração usa-se `p=61`, `q=53`, `n=3233`, `φ(n)=3120`, `e=17`, `d=2753`.

**Pendente — Guilherme:** apresentar escolha/validação de primos, algoritmo de Euclides para `mdc(e,φ(n))`, Euclides estendido ou equivalente para o inverso `d`, justificativa formal e implementação/testes de `keygen.py`. A descrição acima apenas estabelece a interface necessária para a parte seguinte.

{{PARTE_THIAGO}}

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

{{CODIGO_RSA}}

## Apêndice B — Demonstração isolada: demo_thiago.py

{{CODIGO_DEMO}}
