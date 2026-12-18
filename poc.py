"""
Prova de conceito: custo de algoritmos de hash de senha
SHA-256 (sem custo), PBKDF2-SHA256, bcrypt e Argon2id.

Modelo de ameaca: o banco de senhas vazou e o atacante faz ataque
de dicionario offline. Quanto mais caro cada hash, menos tentativas
por segundo o atacante consegue.

Uso:  python poc.py            (roda tudo, ~1 a 3 minutos)
Saida: resultados/resultados.csv, resultados/tempo_por_hash.png,
       resultados/ataque_dicionario.png, resultados/ambiente.txt
"""
import csv
import hashlib
import os
import platform
import statistics
import sys
import time

import bcrypt
from argon2 import PasswordHasher
from argon2.low_level import Type, hash_secret_raw

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPETICOES = 15          # medicoes por configuracao (usa-se a mediana)
SENHA = b"Senha@2026"
SAL = os.urandom(16)
TAMANHO_DICIONARIO = 14_344_391   # tamanho da lista RockYou, usado so para estimativa
PASTA = "resultados"


# ---------- configuracoes testadas ----------
def sha256(s):
    return hashlib.sha256(SAL + s).digest()

def pbkdf2(iteracoes):
    return lambda s: hashlib.pbkdf2_hmac("sha256", s, SAL, iteracoes)

def bcrypt_custo(custo):
    sal = bcrypt.gensalt(rounds=custo)
    return lambda s: bcrypt.hashpw(s, sal)

def argon2id(t, m_kib, p=1):
    return lambda s: hash_secret_raw(s, SAL, time_cost=t, memory_cost=m_kib,
                                     parallelism=p, hash_len=32, type=Type.ID)

CONFIGS = [
    # (algoritmo, parametros, memoria_kib, funcao)
    ("SHA-256",  "1 iteracao",          0,      sha256),
    ("PBKDF2",   "600.000 iteracoes",   0,      pbkdf2(600_000)),   # recomendacao OWASP
    ("bcrypt",   "custo 10",            4,      bcrypt_custo(10)),
    ("bcrypt",   "custo 12",            4,      bcrypt_custo(12)),
    ("Argon2id", "t=2, m=19 MiB",       19456,  argon2id(2, 19456)),  # minimo OWASP
    ("Argon2id", "t=3, m=64 MiB",       65536,  argon2id(3, 65536)),  # RFC 9106 (2a opcao)
]


def medir(func):
    func(SENHA)  # aquecimento
    tempos = []
    for _ in range(REPETICOES):
        inicio = time.perf_counter()
        func(SENHA)
        tempos.append(time.perf_counter() - inicio)
    return statistics.median(tempos), statistics.stdev(tempos)


def salvar_ambiente():
    from importlib.metadata import version
    with open(os.path.join(PASTA, "ambiente.txt"), "w") as f:
        f.write(f"Python: {sys.version.split()[0]}\n")
        f.write(f"Sistema: {platform.platform()}\n")
        f.write(f"Processador: {platform.processor() or platform.machine()}\n")
        f.write(f"Nucleos: {os.cpu_count()}\n")
        f.write(f"bcrypt: {version('bcrypt')}\n")
        f.write(f"argon2-cffi: {version('argon2-cffi')}\n")
        f.write(f"matplotlib: {version('matplotlib')}\n")
        f.write(f"Repeticoes por configuracao: {REPETICOES}\n")


def main():
    os.makedirs(PASTA, exist_ok=True)
    salvar_ambiente()
    linhas = []
    print(f"{'Algoritmo':<10} {'Parametros':<22} {'Mediana (ms)':>13} {'Hash/s':>12} {'Dicionario':>14}")
    for nome, params, mem, func in CONFIGS:
        mediana, desvio = medir(func)
        hps = 1 / mediana
        horas = TAMANHO_DICIONARIO / hps / 3600   # 1 nucleo, 1 senha-alvo
        linhas.append({
            "algoritmo": nome, "parametros": params, "memoria_kib": mem,
            "mediana_ms": round(mediana * 1000, 4),
            "desvio_ms": round(desvio * 1000, 4),
            "hashes_por_segundo": round(hps, 1),
            "horas_dicionario_1_nucleo": round(horas, 4),
        })
        print(f"{nome:<10} {params:<22} {mediana*1000:>13.4f} {hps:>12.1f} {horas:>12.4f} h")

    with open(os.path.join(PASTA, "resultados.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=linhas[0].keys())
        w.writeheader()
        w.writerows(linhas)

    rotulos = [f"{l['algoritmo']}\n{l['parametros']}" for l in linhas]

    # Grafico 1: tempo por hash (escala log)
    plt.figure(figsize=(9, 4.5))
    plt.bar(rotulos, [l["mediana_ms"] for l in linhas], color="#3b6ea5")
    plt.yscale("log")
    plt.ylabel("Tempo por hash (ms, escala log)")
    plt.title("Custo de cada algoritmo de hash de senha")
    plt.xticks(fontsize=8)
    plt.tight_layout()
    plt.savefig(os.path.join(PASTA, "tempo_por_hash.png"), dpi=200)
    plt.close()

    # Grafico 2: tempo para percorrer o dicionario
    plt.figure(figsize=(9, 4.5))
    plt.bar(rotulos, [l["horas_dicionario_1_nucleo"] for l in linhas], color="#a5483b")
    plt.yscale("log")
    plt.ylabel("Horas (escala log)")
    plt.title("Tempo estimado para testar 14,3 milhoes de senhas (1 nucleo de CPU)")
    plt.xticks(fontsize=8)
    plt.tight_layout()
    plt.savefig(os.path.join(PASTA, "ataque_dicionario.png"), dpi=200)
    plt.close()

    # Verificacao funcional: ataque de dicionario real e pequeno
    print("\nAtaque de dicionario pequeno (100 palavras, senha na ultima posicao):")
    dicionario = [f"senha{i}".encode() for i in range(99)] + [SENHA]
    for nome, params, _, func in [CONFIGS[0], CONFIGS[3], CONFIGS[4]]:
        alvo = func(SENHA)
        inicio = time.perf_counter()
        achou = next(p for p in dicionario if func(p) == alvo)
        print(f"  {nome} ({params}): encontrada '{achou.decode()}' em "
              f"{time.perf_counter() - inicio:.3f} s")

    print(f"\nResultados salvos em ./{PASTA}/")


if __name__ == "__main__":
    main()
