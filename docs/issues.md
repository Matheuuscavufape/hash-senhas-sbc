# Issues para abrir no GitHub

Etiquetas: `pesquisa`, `codigo`, `escrita`

| # | Título | Etiqueta | Sprint |
|---|---|---|---|
| 1 | Definir tema, problema, objetivo, escopo e riscos | pesquisa | 1 |
| 2 | Selecionar 5 artigos de 2024 a 2026 com DOI | pesquisa | 1 |
| 3 | Preencher ficha de leitura dos 5 artigos | pesquisa | 1 |
| 4 | Montar tabela comparativa e BibTeX | pesquisa | 1 |
| 5 | Escrever introdução e trabalhos relacionados | escrita | 1 |
| 6 | Definir lacuna, perguntas de pesquisa e hipóteses | pesquisa | 2 |
| 7 | Escrever metodologia e modelo de ameaça | escrita | 2 |
| 8 | Desenhar diagrama da arquitetura da prova de conceito | escrita | 2 |
| 9 | Configurar ambiente e registrar versões | codigo | 2 |
| 10 | Implementar benchmark de SHA-256, PBKDF2, bcrypt e Argon2id | codigo | 3 |
| 11 | Implementar ataque de dicionário pequeno de verificação | codigo | 3 |
| 12 | Gerar CSV e gráficos | codigo | 3 |
| 13 | Escrever resultados, discussão e ameaças à validade | escrita | 4 |
| 14 | Escrever conclusão, resumo e abstract | escrita | 4 |
| 15 | Formatar no modelo SBC e conferir DOIs | escrita | 4 |

## Proposta de projeto (para a issue 1)

- **Tema:** armazenamento seguro de senhas.
- **Problema:** vazamentos de bancos de dados expõem hashes de senha; se o
  algoritmo for rápido, o atacante testa bilhões de senhas por segundo.
- **Objetivo:** medir e comparar o custo de SHA-256, PBKDF2, bcrypt e Argon2id
  nas configurações recomendadas pela OWASP e pela RFC 9106.
- **Escopo:** ataque de dicionário offline contra uma única senha, medido em CPU.
  Fora do escopo: ataque com GPU, ataques online e políticas de senha.
- **Riscos:** medições dependem da máquina (mitigação: mediana de 15 repetições
  e registro do ambiente); a CPU subestima o poder do atacante (mitigação:
  discutir na seção de ameaças à validade).
