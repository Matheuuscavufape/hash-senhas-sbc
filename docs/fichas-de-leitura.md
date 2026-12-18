# Fichas de leitura

> Leia pelo menos o resumo e as conclusões de cada artigo e ajuste estas fichas
> com o que você entendeu. Confira cada DOI em https://doi.org.

## 1. Saran (2024)
- **Referência:** On time-memory trade-offs for password hashing schemes. Frontiers in Computer Science, 6. DOI 10.3389/fcomp.2024.1368362
- **Tipo:** revisão curta (mini review), revista com revisão por pares
- **Objetivo:** revisar ataques de compromisso tempo-memória (TMTO) contra esquemas de hash de senha.
- **Método:** revisão da literatura sobre PBKDF2, bcrypt, scrypt e Argon2.
- **Resultados:** dá orientação a desenvolvedores e administradores sobre como atualizar práticas criptográficas.
- **Relação com este trabalho:** base teórica sobre por que custo de memória importa.
- **Limitação:** não faz medições próprias.

## 2. Tippe e Berner (2025)
- **Referência:** Evaluating Argon2 Adoption and Effectiveness in Real-World Software. Springer. DOI 10.1007/978-3-032-00627-1_2 (também arXiv:2504.17121)
- **Objetivo:** medir a eficácia do Argon2 contra ataques e o seu uso real em projetos do GitHub.
- **Método:** simulação de ataque com modelo econômico (custo baseado em mineração de criptomoedas) e dataset RockYou; análise de repositórios do GitHub.
- **Resultados:** a configuração de 46 MiB da OWASP reduz em 42,5% a taxa de comprometimento em relação ao SHA-256 para senhas fortes; 46,6% dos projetos usam parâmetros mais fracos que os da OWASP; senhas fracas continuam vulneráveis.
- **Relação com este trabalho:** o mais próximo; compara Argon2 com SHA-256.
- **Limitação:** não compara bcrypt e PBKDF2 nas mesmas condições.

## 3. Ulutas e Celiktas (2025)
- **Referência:** Evaluation of Password Hashing Competition Finalists... Black Sea Journal of Engineering and Science, 8(6), 1841-1855. DOI 10.34248/bsengineering.1670109
- **Objetivo:** avaliar os nove finalistas da Password Hashing Competition.
- **Método:** levantamento bibliográfico, benchmarks de desempenho e mapeamento para normas (NIST SP 800-63B, OWASP ASVS, PCI DSS, LGPD/GDPR).
- **Resultados:** recomendações de uso e um modelo voltado a conformidade e prontidão pós-quântica.
- **Relação com este trabalho:** mostra como relacionar escolha de algoritmo com normas.
- **Limitação:** foco nos finalistas da PHC, não nas configurações recomendadas hoje.

## 4. Shi, Li e Li (2025)
- **Referência:** System Password Security: Attack and Defense Mechanisms. arXiv:2510.10246
- **Tipo:** preprint (sem revisão por pares confirmada)
- **Objetivo:** avaliar ataques a senhas e a eficácia de defesas.
- **Método:** John the Ripper e Hashcat contra hashes MD5, SHA-256 e bcrypt (custo 10) de 50 senhas, com três dicionários.
- **Resultados:** MD5 e SHA-256 foram quebrados rápido; a velocidade contra bcrypt foi cerca de um milionésimo da do MD5.
- **Relação com este trabalho:** experimento parecido, com ferramentas de ataque reais.
- **Limitação:** não inclui Argon2id nem PBKDF2; hardware limitado.

## 5. Das e Kundu (2025)
- **Referência:** Advancing Honeywords for Real-World Authentication Security. arXiv:2510.22971
- **Tipo:** artigo de posição (preprint)
- **Objetivo:** defender o uso de honeywords (senhas falsas que denunciam vazamento) em sistemas reais.
- **Método:** revisão de trabalhos e proposta de um middleware para Django e Keycloak.
- **Resultados:** a principal lacuna é a implantação, não a geração de senhas falsas; traz uma tabela de tempos de quebra de Argon2id, bcrypt e scrypt em GPU.
- **Relação com este trabalho:** defesa complementar ao hash lento; dados de GPU para a discussão.
- **Limitação:** não faz medições próprias de hash.

## Lacuna identificada
Nenhum dos cinco trabalhos compara, lado a lado e com código aberto e reproduzível,
SHA-256, PBKDF2, bcrypt e Argon2id nas configurações recomendadas atualmente pela OWASP.
