# Roteiro sugerido — 20 minutos

**Estado em 30/11/2026:** divisão de 20 minutos; código e demonstrações técnicas executados. Slides, ensaio e revisão final do PDF ainda não foram verificados.

1. **Nicole — 3 min:** cenário SecureDocs, ameaças e problema de Alice, Bob e Mallory.
2. **Guilherme — 4 min:** escolha de `p`, `q`; cálculo de `n`, `φ(n)`, `e`, `d`; chaves pública e privada. Mostrar os valores gerados no exemplo.
3. **Thiago — 5 min:** fórmulas `c=m^e mod n` e `m=c^d mod n`, cálculo `65→2790→65`, demonstração de `demo_thiago.py`, limites do RSA sem padding e ataque de substituição da chave pública.
4. **Mateus — 4 min:** demonstração integrada, resultados e caso de erro. Ver sequência abaixo.
5. **Marini — 3 min:** comparação executada com biblioteca real, diferenças de segurança e desempenho sob condições declaradas, conclusão.
6. **Equipe — 1 min:** síntese e perguntas imediatas.

Artefatos a exibir: PDF revisado pela equipe, código do repositório, demonstrações executadas e resultados de testes. Antes da apresentação, conferir a versão do `main`, os comandos no computador usado e o tempo total do grupo.

## Demonstração prática de Mateus — 4 minutos

**0:00 a 0:45 | Mostrar o fluxo.** “O `main.py` liga a geração de chaves à cifragem e à decifragem. A demonstração começa com os primos 61 e 53 e usa o par que o programa acabou de gerar.”

**0:45 a 2:00 | Executar `python3 main.py`.** Aponte o módulo 3233 e a sequência 65 → 2790 → 65. Mostre que “Olá, Bob!” volta com o acento e a pontuação. Explique que há dez inteiros na saída porque a cifragem é feita por byte, e o “á” ocupa dois bytes em UTF-8.

**2:00 a 3:15 | Executar `python3 -m unittest -v test_rsa`.** Mostre os cinco testes passando. Abra o teste `test_rejeita_mensagem_fora_do_intervalo` e explique que, para o módulo 3233, o maior inteiro aceito é 3232. Passar 3233 precisa provocar `ValueError`.

**3:15 a 4:00 | Passar para Marini.** “O teste confirmou que o texto e o número foram recuperados com as chaves geradas. Aqui a gente consegue ver cada etapa porque os números são pequenos e a cifragem é por byte. A próxima parte compara esse comportamento com uma implementação de biblioteca.”

**Antes de apresentar:** aumente a fonte do terminal e execute os dois comandos na raiz do projeto. No Windows, use `python` se `python3` não estiver disponível.
