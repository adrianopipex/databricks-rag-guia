"""Mede a busca por palavra-chave. Uso: python scripts/medir_palavras.py

Usa só as perguntas de ajuste. As finais ficam fechadas até a comparação com a busca vetorial.
"""
import csv
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(RAIZ), str(RAIZ / "scripts")]

from conferir_base import conferir, ler_documentos, ler_perguntas
from guia.busca_palavras import Busca


def versoes(docs):
    todos = list(docs.values())
    vigentes = [d for d in todos if d["situacao"] == "vigente"]
    return {
        "literal": Busca(todos, simplificar=False),
        "simplificada": Busca(todos),
        "vigentes": Busca(vigentes),
    }


def posicao(fontes, achados):
    return next((i for i, (d, _) in enumerate(achados, 1) if d in fontes), 0)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    docs, todas = ler_documentos(), ler_perguntas()
    erros = conferir(docs, todas)
    if erros:
        sys.exit("Corrija a base antes de medir:\n" + "\n".join(erros))
    perguntas = [p for p in todas if p["conjunto"] == "ajuste"]
    com = [p for p in perguntas if p["documentos"]]
    linhas = {p["id"]: {k: p[k] for k in ("id", "tipo", "pergunta", "documentos")} for p in perguntas}

    print(f"{len(com)} perguntas com resposta\n\n{'Versão':<14}{'1º lugar':>10}{'3 primeiros':>13}{'MRR':>7}   erros nos 3 primeiros")
    for nome, busca in versoes(docs).items():
        pos = {}
        for p in perguntas:
            achados = busca.procurar(p["pergunta"], len(docs))
            linhas[p["id"]][nome] = ";".join(d for d, _ in achados[:5])
            linhas[p["id"]][nome + "_pontos"] = f"{achados[0][1]:.2f}" if achados else "0"
            pos[p["id"]] = posicao(p["documentos"].split(";"), achados) if p["documentos"] else None
        v = [pos[p["id"]] for p in com]
        falhas = [p["id"] for p in com if not 1 <= pos[p["id"]] <= 3]
        print(f"{nome:<14}{sum(x == 1 for x in v):>10}{sum(1 <= x <= 3 for x in v):>13}"
              f"{sum(1 / x for x in v if x) / len(v):>7.2f}   {', '.join(falhas) or 'nenhum'}")
        for tipo in ("direta", "outras_palavras", "desatualizado"):
            t = [pos[p["id"]] for p in com if p["tipo"] == tipo]
            print(f"  {tipo:<18}{sum(x == 1 for x in t)} e {sum(1 <= x <= 3 for x in t)} de {len(t)}")

    print("\nPontos do primeiro resultado (versão vigentes)")
    for rotulo, grupo in (("com resposta", com), ("sem resposta", [p for p in perguntas if not p["documentos"]])):
        print(f"  {rotulo}: " + ", ".join(sorted((linhas[p['id']]['vigentes_pontos'] for p in grupo), key=float)))

    saida = RAIZ / "resultados" / "palavras_ajuste.csv"
    with open(saida, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(next(iter(linhas.values()))), lineterminator="\n")
        w.writeheader()
        w.writerows(linhas.values())


if __name__ == "__main__":
    main()
