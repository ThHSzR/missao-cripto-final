# SecureDocs/TechSecure — Missão 4: criptografia assimétrica

**Rascunho parcial do documento escrito.** A seção de Thiago e a implementação de `rsa.py` estão concluídas; as seções atribuídas aos demais integrantes requerem autoria, experimentos e revisão antes da entrega do grupo. Este documento não descreve um sistema SecureDocs operacional.

## 1. Introdução — Nicole (rascunho para revisão)

No cenário proposto, o SecureDocs transmite informações sigilosas sem proteção suficiente. Alice precisa enviar um documento a Bob pela rede controlada por Mallory, embora não tenham compartilhado uma chave secreta. A Missão 4 estuda como a criptografia assimétrica pode contribuir para a distribuição de um segredo e quais condições adicionais são necessárias para comunicação segura.

**Pendente — Nicole:** revisar contexto, objetivos, escopo e formatação final conforme orientações da disciplina.

{{PARTE_GUILHERME}}

{{PARTE_THIAGO}}

## 4. Documentação do código, resultados e integração — Mateus

O programa `main.py` chama `gerar_chaves(61, 53, 17, verbose=True)` para gerar o par de chaves. Em seguida, usa a chave pública para cifrar um inteiro e um texto e usa a chave privada para recuperar as duas entradas. O programa compara os resultados com os valores originais e termina com erro se houver divergência. Os parâmetros fixos permitem repetir a demonstração com a mesma saída.

No teste numérico, o módulo foi 3233, φ(n) foi 3120 e a geração produziu as chaves (17, 3233) e (2753, 3233). A cifragem de 65 produziu 2790, e a decifragem devolveu 65. No teste textual, “Olá, Bob!” produziu dez cifras, uma por byte UTF-8. O caractere “á” ocupa dois bytes. A decifragem reconstituiu o texto com o acento e a pontuação.

A verificação foi executada em Linux com Python 3.14.4, sem dependências externas. Os cinco testes de integração passaram. Eles cobrem o vetor de referência, texto UTF-8 com outro par de chaves, valores de fronteira e múltiplos dos primos, entrada fora do intervalo e rejeição de primos iguais. Os 11 testes de regressão de `rsa.py` também passaram.

```text
python3 main.py
python3 -m unittest -v test_rsa
python3 -m unittest discover -s tests -v
```

O experimento valida a recuperação das entradas com o par gerado. Os primos pequenos e a cifragem determinística por byte restringem o exemplo à finalidade didática. No cenário do SecureDocs, Alice também precisa autenticar a chave pública de Bob antes de usá-la.

## 5. Comparação com biblioteca real — Marini (estrutura pendente)

Comparar, após implementação, o RSA de livro-texto com um esquema de biblioteca criptográfica mantida, como RSA-OAEP com chaves adequadas. Registrar biblioteca e versão, codificação, padding, tamanho de chave, limites de mensagem, erros e resultados de testes. A medição de desempenho, se feita, exige condições comparáveis e registro do método. A API didática por byte não é equivalente a RSA-OAEP.

**Pendente — Marini:** implementar `rsa_library.py`, executar a comparação e redigir a análise. Não há resultados de biblioteca neste relatório.

## 6. Conclusão — Marini (provisória)

A parte implementada demonstra a reversibilidade matemática da cifragem RSA no exemplo de números pequenos. Isso não estabelece confidencialidade prática no SecureDocs. Para o cenário de Mallory, a autenticidade da chave pública é essencial; proteção de documentos reais também exige mecanismos adicionais. A conclusão final depende da comparação com biblioteca.

## 7. Referências bibliográficas — lista inicial a completar

MORIARTY, K. et al. *PKCS #1: RSA Cryptography Specifications Version 2.2*. RFC 8017, 2016. Disponível em: https://www.rfc-editor.org/rfc/rfc8017.html. Acesso em: 30 nov. 2026.

TECHSECURE/SECUREDOCS. *Missão 4 — O problema da distribuição de chaves*. Enunciado `4_M_PBL_Assimetrica.pdf`, material fornecido pela disciplina, sem dados editoriais informados.

**Pendente — Marini/equipe:** ampliar as referências realmente usadas e uniformizar o formato exigido pelo curso.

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
