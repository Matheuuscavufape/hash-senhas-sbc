# Custo de algoritmos de hash de senha contra ataques de dicionário offline

**Disciplina:** Segurança de Informação, 2026.2, UFAPE
**Equipe:**
- Matheus Moura Cavalcante (matheus.mcavalcante@ufape.edu.br)
- Rian Vilela (rian.vilela@ufape.edu.br)

## Descrição

Este projeto compara quatro formas de armazenar senhas: SHA-256 (sem custo),
PBKDF2-SHA256, bcrypt e Argon2id. Medimos o tempo de cada hash e estimamos
quanto tempo um atacante levaria para testar um dicionário de 14,3 milhões
de senhas depois do vazamento de um banco de dados.

**Pergunta principal:** quanto os algoritmos com custo ajustável aumentam o
tempo de um ataque de dicionário offline, em comparação com um hash rápido?

## Como executar

Requisitos: Python 3.10 ou mais recente.

```bash
pip install -r requirements.txt
python poc.py
```

A execução leva de 1 a 3 minutos. Os resultados ficam na pasta `resultados/`:

| Arquivo | Conteúdo |
|---|---|
| `resultados.csv` | Tempo mediano, desvio, hashes por segundo e horas estimadas |
| `tempo_por_hash.png` | Gráfico do custo de cada configuração |
| `ataque_dicionario.png` | Gráfico do tempo estimado de ataque |
| `ambiente.txt` | Versões do Python, das bibliotecas e da máquina |

## Estrutura

```
poc.py            prova de conceito
requirements.txt  dependências
resultados/       saídas geradas
artigo/           artigo no modelo SBC (LaTeX)
docs/             ficha de leitura, tabela comparativa e diagramas
```

## Limitações

As medições usam um núcleo de CPU. Um atacante real usa GPU, que favorece
muito o SHA-256 e o PBKDF2 e favorece menos o Argon2id, que exige memória.
Isso está discutido na seção de ameaças à validade do artigo.
