"""Compara as buscas nas mesmas perguntas. Uso: python scripts/comparar_buscas.py ajuste --perfil PERFIL

Todas procuram só em documentos vigentes. Grava resultados/buscas_<conjunto>.csv e reaproveita o que já foi consultado.
"""
import argparse
import csv
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(RAIZ), str(RAIZ / "scripts"), str(RAIZ / "databricks")]
from conferir_base import ler_documentos, ler_perguntas
from guia.busca_palavras import Busca
from testar_indice import buscar

VERSOES = ["palavras", "vetorial", "mista", "soma"]
QUANTOS = 5


def somar(*listas, k=60):
    """Junta listas pela posição de cada documento (reciprocal rank fusion)."""
    pontos = {}
    for lista in listas:
        for i, d in enumerate(lista, 1):
            pontos[d] = pontos.get(d, 0) + 1 / (k + i)
    return sorted(pontos, key=lambda d: (-pontos[d], d))


def consultar(conjunto, perfil):
    arquivo = RAIZ / "resultados" / f"buscas_{conjunto}.csv"
    if arquivo.exists():
        with open(arquivo, encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    perguntas = [p for p in ler_perguntas() if p["conjunto"] == conjunto]
    palavras = Busca([d for d in ler_documentos().values() if d["situacao"] == "vigente"])

    def uma(p):
        a = [d for d, _ in palavras.procurar(p["pergunta"], 10)]
        v = [d for d, _, _ in buscar(perfil, p["pergunta"], "ANN", quantos=10)]
        m = [d for d, _, _ in buscar(perfil, p["pergunta"], "HYBRID", quantos=10)]
        linha = {k: p[k] for k in ("id", "tipo", "pergunta", "documentos")}
        return linha | {n: ";".join(x[:QUANTOS]) for n, x in zip(VERSOES, (a, v, m, somar(a, v)))}

    with ThreadPoolExecutor(4) as grupo:
        linhas = list(grupo.map(uma, perguntas))
    with open(arquivo, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(linhas[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(linhas)
    return linhas


def posicao(linha, versao):
    certos = linha["documentos"].split(";")
    return next((i for i, d in enumerate(linha[versao].split(";"), 1) if d in certos), 0)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("conjunto", choices=["ajuste", "final", "reforco", "final2"])
    p.add_argument("--perfil", required=True)
    a = p.parse_args()
    com = [x for x in consultar(a.conjunto, a.perfil) if x["documentos"]]
    print(f"{len(com)} perguntas com resposta\n{'Versão':<10}{'1º':>5}{'até 3º':>8}{'até 5º':>8}{'MRR':>7}   fora dos 3 primeiros")
    for v in VERSOES:
        pos = {x["id"]: posicao(x, v) for x in com}
        n = [sum(1 <= i <= k for i in pos.values()) for k in (1, 3, 5)]
        mrr = sum(1 / i for i in pos.values() if i) / len(pos)
        print(f"{v:<10}{n[0]:>5}{n[1]:>8}{n[2]:>8}{mrr:>7.2f}   {', '.join(k for k, i in pos.items() if not 1 <= i <= 3) or 'nenhuma'}")
        por_tipo = {t: [pos[x["id"]] for x in com if x["tipo"] == t] for t in ("direta", "outras_palavras", "sim_nao", "desatualizado")}
        print("  " + " | ".join(f"{t}: {sum(i == 1 for i in l)} e {sum(1 <= i <= 3 for i in l)} de {len(l)}" for t, l in por_tipo.items()))


if __name__ == "__main__":
    main()
