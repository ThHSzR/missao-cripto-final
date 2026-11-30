# Missão 4 — Criptografia assimétrica no SecureDocs

Repositório de trabalho da equipe para a **Missão 4: o problema da distribuição de chaves**, do estudo de caso SecureDocs/TechSecure. O enunciado pede explicar a geração de chaves RSA, implementar uma versão educacional com números pequenos, compará-la posteriormente com uma biblioteca criptográfica real e apresentar os artefatos em 20 minutos.

> **Estado atual:** a geração de chaves, a cifragem, a decifragem e a integração do RSA didático estão implementadas e testadas; o relatório em PDF é um **rascunho parcial**, ainda não é a entrega final do grupo.

## Entregas e responsáveis

| Integrante | Documento | Código e prática | Estado |
| --- | --- | --- | --- |
| Nicole | Introdução e contextualização; organização e formatação final | Revisão da unidade do relatório | Pendente de revisão/autoria |
| Guilherme | Referencial teórico e fundamentos matemáticos: `p`, `q`, `n`, `φ(n)`, `e`, `d` | `keygen.py`: geração das chaves | Implementado |
| Thiago | Descrição matemática e didática da cifragem e decifragem | `rsa.py`, `demo_thiago.py`, `tests/test_rsa_thiago.py` | **Concluído e testado** |
| Mateus | Documentação do código, resultados e demonstração | `main.py`, `test_rsa.py`: integração e testes do conjunto | **Concluído e testado** |
| Marini | Comparação com biblioteca, conclusão e referências finais | `rsa_library.py`: implementação com biblioteca real | Esqueleto |

Os nomes são os informados para a divisão do trabalho. Os arquivos pendentes lançam `NotImplementedError` ou contêm apenas instruções, para que ninguém confunda planejamento com funcionalidade entregue.

## Arquivos

```text
.
├── README.md
├── rsa.py                         # Thiago: RSA didático funcional
├── demo_thiago.py                 # Exemplo isolado, sem depender de keygen.py
├── tests/test_rsa_thiago.py       # Testes da parte de Thiago
├── keygen.py                      # Guilherme: geração de chaves
├── main.py                        # Mateus: demonstração integrada
├── test_rsa.py                    # Mateus: testes de integração
├── rsa_library.py                 # Marini: esqueleto
└── docs/
    ├── parte_thiago.md           # Texto completo de Thiago, pronto para revisão
    ├── relatorio_missao4.md       # Rascunho parcial do relatório exigido
    ├── relatorio_missao4.pdf      # Mesmo rascunho em formato de entrega
    └── roteiro_apresentacao.md    # Divisão sugerida dos 20 minutos
```

## Executar o RSA didático

Requer Python **3.10 ou superior**. Não há dependências externas para o RSA didático nem para os testes.

```powershell
python main.py
python -m unittest -v test_rsa
python -m unittest discover -s tests -v
```

Em Linux/macOS, use `python3` se `python` não apontar para Python 3.10+. O exemplo usa `p=61`, `q=53`, `n=3233`, `φ(n)=3120`, `e=17`, `d=2753`: `m=65` resulta em `c=2790` e volta a `65`.

API de `rsa.py`:

```python
from rsa import cifrar, decifrar, cifrar_texto, decifrar_texto

chave_publica = (17, 3233)  # (e, n)
chave_privada = (2753, 3233) # (d, n)

cifra = cifrar(65, chave_publica)                    # 2790
mensagem = decifrar(cifra, chave_privada)            # 65
cifras = cifrar_texto("Olá", chave_publica)          # lista por byte UTF-8
texto = decifrar_texto(cifras, chave_privada)         # "Olá"
```

`cifrar` e `decifrar` aceitam somente inteiros no intervalo `0 <= valor < n`. As funções de texto exigem `n > 255` e cifram cada byte UTF-8 separadamente, apenas para visualizar o mecanismo. Entradas ou chaves estruturalmente inválidas geram exceção. **A implementação não verifica se a chave foi gerada corretamente**; essa responsabilidade pertence a `keygen.py`.

## Integração

1. `keygen.py` gera as chaves RSA.
2. `main.py` usa as chaves geradas para cifrar e decifrar um inteiro e um texto UTF-8. `test_rsa.py` verifica a integração e `demo_thiago.py` oferece um exemplo isolado com chaves fixas.
3. Marini implementa `rsa_library.py` com uma biblioteca mantida, chaves de tamanho apropriado e **RSA-OAEP**; documenta versão, parâmetros, tratamento de erros e comparação de segurança/comportamento. O exemplo didático por byte não deve ser apresentado como equivalente à biblioteca.
4. Nicole reúne, revisa e formata as seções. A equipe fecha a conclusão, as referências e o PDF final; ensaia o roteiro de 20 minutos.

## Limites de segurança e escopo

Este é **RSA de livro-texto**: sem padding, determinístico e maleável. As chaves pequenas podem ser fatoradas facilmente. O modo por byte revela padrões. Não use este código para proteger documentos, senhas, mensagens ou chaves reais.

A chave pública de Bob precisa ser **autenticada**. Se Mallory puder substituí-la, Alice pode cifrar para Mallory sem perceber. RSA sozinho também não comprova autoria nem integridade. Uma arquitetura real para o SecureDocs precisa de gerenciamento de chaves, criptografia híbrida autenticada para documentos, assinaturas quando houver exigência de autenticidade/não repúdio, autenticação de usuários e transporte seguro; essas integrações estão fora do código pronto nesta etapa.

Referência normativa para distinguir a primitiva RSA dos esquemas seguros: [RFC 8017, seções 5 e 7](https://www.rfc-editor.org/rfc/rfc8017.html).

## Critérios ainda pendentes da missão

- Comparação executada com biblioteca real por Marini.
- Revisão da introdução, conclusão, bibliografia e formatação final pela equipe.
- Apresentação preparada e ensaiada em 20 minutos.

O [texto de Thiago](docs/parte_thiago.md), o [relatório parcial](docs/relatorio_missao4.md) e o [roteiro](docs/roteiro_apresentacao.md) dão base concreta para fechar esses itens. O PDF é gerado pelo script `tools/gerar_relatorio.py` a partir do Markdown e do código atual.

Para atualizar o PDF depois de editar essas fontes, instale `reportlab` no ambiente de geração e execute `python tools/gerar_relatorio.py`. A execução normal da demonstração e dos testes não precisa dessa biblioteca.
