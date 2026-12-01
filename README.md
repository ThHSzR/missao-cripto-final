# Missão 4 — Criptografia assimétrica no SecureDocs

Projeto da equipe para a **Missão 4: o problema da distribuição de chaves** do caso SecureDocs/TechSecure. Alice precisa se comunicar com Bob sem uma chave secreta compartilhada previamente, enquanto Mallory controla a rede. O foco da missão é compreender o RSA, implementar uma versão educacional com números pequenos e compará-la com uma biblioteca criptográfica real.

> **Estado em 30/11/2026:** geração de chaves, cifragem/decifragem, demonstração integrada e comparação com `cryptography` estão implementadas. O relatório existe em Markdown e PDF, mas **a introdução e a formatação final de Nicole ainda precisam de revisão**. O roteiro coletivo distribui 20 minutos; slides e ensaio não foram verificados. Este repositório não implementa o sistema SecureDocs completo.

## Responsabilidades e estado observado

| Integrante | Documento | Código/prática | Estado |
| --- | --- | --- | --- |
| Nicole | Introdução, contextualização e revisão/formatação final | Consolidar o documento | Introdução em rascunho; revisão final pendente |
| Guilherme | Referencial teórico e matemática da geração de chaves | `keygen.py`, `tests/test_keygen.py` | Implementado; 14 testes passaram |
| Thiago | Descrição matemática e didática da cifragem/decifragem | `rsa.py`, `demo_thiago.py`, `tests/test_rsa_thiago.py` | Implementado; 11 testes passaram |
| Mateus | Documentação da integração e resultados | `main.py`, `test_rsa.py` | Implementado; 5 testes de integração passaram |
| Marini | Comparação, conclusão e referências | `rsa_library.py` com `cryptography` | Implementado; demonstração executada localmente; revisão final do texto ainda é coletiva |

Os resultados acima foram conferidos no código atual, não indicam que o documento e a apresentação já estejam prontos para entrega.

## Conferência do enunciado da Missão 4

| Requisito | Evidência no repositório | Situação |
| --- | --- | --- |
| Escolha de `p` e `q`; cálculo de `n`, `φ(n)`, `e`, `d`; chaves pública/privada | `keygen.py`, `docs/parte_guilherme.md` | Implementado e testado com números pequenos |
| Cifragem e decifragem RSA | `rsa.py`, `docs/parte_thiago.md` | Implementado e testado |
| Versão educacional do RSA | `main.py` integra `keygen.py` e `rsa.py` | Demonstração e testes de integração passaram |
| Comparação com biblioteca real | `rsa_library.py`, seção 5 do relatório | Código e análise presentes; demonstração com RSA-OAEP executada |
| Documento em PDF ou DOCX com introdução, teoria, algoritmos, código, conclusão e referências | `docs/relatorio_missao4.pdf` e fontes Markdown | Estrutura e conteúdo presentes; introdução/formatação final ainda dependem de revisão |
| Apresentação de 20 minutos com os artefatos | `docs/roteiro_apresentacao.md` | Distribuição de tempo presente; slides e ensaio não verificados |

## Executar e testar

Requer **Python 3.10+**. A implementação educacional usa somente a biblioteca padrão:

```powershell
python main.py
python demo_thiago.py
python -m unittest -v test_rsa
python -m unittest discover -s tests -v
```

Para a comparação com biblioteca, instale a dependência em um ambiente virtual e execute separadamente:

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-library.txt
.\.venv\Scripts\python rsa_library.py
```

Em Linux/macOS, ative o ambiente virtual com `. .venv/bin/activate` e use `python` (ou `python3`, conforme a instalação). O `main.py` demonstra o RSA didático; a comparação com biblioteca é um programa independente.

**Validação observada em 30/11/2026:** `python -m unittest discover -s tests -v` passou com **25 testes** (14 de geração de chaves e 11 de cifragem/decifragem); `python -m unittest -v test_rsa` passou com **5 testes**; `python main.py` recuperou `65` e `"Olá, Bob!"`. A execução de `rsa_library.py` passou com `cryptography 50.0.2` em Python 3.12.14: confirmou a ida e volta, cifras diferentes para a mesma entrada, limite de 190 bytes, rejeição de 191 bytes e de cifra adulterada. Os tempos numéricos do relatório são registros de outra execução e **não são benchmark comparável**.

## Exemplo e interfaces

Para `p=61`, `q=53`: `n=3233`, `φ(n)=3120`, `e=17` e `d=2753`. A chave pública é `(17,3233)` e a privada `(2753,3233)`. O programa calcula `65 → 2790 → 65`.

`keygen.gerar_chaves(p, q, e)` devolve `((e, n), (d, n))`. `rsa.cifrar(m, chave_publica)` e `rsa.decifrar(c, chave_privada)` operam em inteiros no intervalo `0 ≤ valor < n`. `rsa.cifrar_texto` e `rsa.decifrar_texto` codificam texto em UTF-8 e tratam cada byte separadamente, exigindo `n > 255`. `rsa_library.py` usa RSA-2048, OAEP/MGF1 com SHA-256 e um único bloco de bytes; não há equivalência de segurança entre os dois programas.

## Arquivos principais

```text
rsa.py, demo_thiago.py, tests/test_rsa_thiago.py     Parte de Thiago
keygen.py, tests/test_keygen.py                       Parte de Guilherme
main.py, test_rsa.py                                 Integração de Mateus
rsa_library.py, requirements-library.txt             Comparação de Marini
docs/parte_thiago.md, docs/parte_guilherme.md        Textos individuais
docs/relatorio_base.md                               Fonte editável do relatório
docs/relatorio_missao4.md, docs/relatorio_missao4.pdf Relatório gerado
docs/roteiro_apresentacao.md                         Divisão dos 20 minutos
tools/gerar_relatorio.py                             Gerador do Markdown e PDF
```

Para atualizar o relatório depois de editar as fontes ou o código, instale `reportlab` no Python usado para gerar o PDF e execute `python tools/gerar_relatorio.py`. Confira visualmente o PDF antes da entrega. Os arquivos `docs/relatorio_missao4.md` e `.pdf` são gerados a partir de `docs/relatorio_base.md`, dos textos individuais e dos módulos atuais.

## Limites de segurança

O RSA educacional é **de livro-texto**: usa primos pequenos, não tem padding, é determinístico e cifra bytes isolados. Não protege documentos reais. A chave pública de Bob também precisa ser autenticada; caso contrário, Mallory pode substituí-la. A demonstração de `rsa_library.py` cobre RSA-OAEP para mensagens curtas, mas não implementa criptografia híbrida, assinaturas digitais, distribuição autenticada de chaves ou o SecureDocs completo. A arquitetura discutida no relatório é uma proposta, não um sistema implantado. Consulte a [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html) para as primitivas RSA e RSAES-OAEP.

## Antes da entrega coletiva

- Nicole: revisar e finalizar introdução, unidade textual, referências e formatação do PDF.
- Equipe: conferir autoria, conteúdo e fontes bibliográficas do relatório gerado.
- Equipe: preparar slides, executar as demonstrações em máquina de apresentação e ensaiar os 20 minutos.
