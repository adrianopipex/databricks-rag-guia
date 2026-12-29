"""Gera respostas e grava em resultados/respostas_<saida>.csv, sem repetir o que já foi feito.

  python scripts/responder.py ajuste final reforco --instrucao 3 --saida correcao_3 --perfil PERFIL

--sem-documento usa só perguntas de sim ou não e tira o documento certo da lista: o esperado é dizer que não sabe.
"""
import argparse
import csv
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(RAIZ), str(RAIZ / "scripts"), str(RAIZ / "databricks"), str(RAIZ / "app")]
from comparar_buscas import VERSOES, consultar
from conferir_base import TIPOS, ler_documentos, ler_perguntas
from criar_base import rodar
from resposta import INSTRUCOES, MODELO, QUANTOS, ler, mensagens


def chamar(perfil, modelo, msgs, limite=400, tentativas=3):
    """Às vezes uma chamada fica sem resposta. Depois de 30 segundos, tenta de novo."""
    for i in range(tentativas):
        try:
            d = rodar(perfil, "serving-endpoints", "query", modelo, limite=30,
                      corpo={"messages": msgs, "max_tokens": limite, "temperature": 0})
            return d["choices"][0]["message"]["content"], d.get("usage", {}).get("total_tokens", 0)
        except subprocess.TimeoutExpired:
            if i == tentativas - 1:
                raise


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("conjuntos", nargs="+", choices=list(TIPOS))
    p.add_argument("--perfil", required=True)
    p.add_argument("--saida", required=True)
    p.add_argument("--instrucao", choices=list(INSTRUCOES), default="4")
    p.add_argument("--busca", choices=VERSOES, default="mista")
    p.add_argument("--sem-documento", action="store_true")
    a = p.parse_args()
    arquivo = RAIZ / "resultados" / f"respostas_{a.saida}.csv"
    if arquivo.exists():
        sys.exit(f"{arquivo.name} já existe")
    docs = ler_documentos()
    perguntas = {x["id"]: x for x in ler_perguntas()}
    linhas = [l for c in a.conjuntos for l in consultar(c, a.perfil)]
    if a.sem_documento:
        linhas = [l for l in linhas if perguntas[l["id"]]["resposta"].startswith(("Sim.", "Não."))]

    def uma(linha):
        x = perguntas[linha["id"]]
        certos = [d for d in x["documentos"].split(";") if d]
        ids = [i for i in linha[a.busca].split(";") if i][:QUANTOS]
        if a.sem_documento:
            ids = [i for i in ids if i not in certos]
        enviados = [docs[i] for i in ids]
        texto, tokens = chamar(a.perfil, MODELO, mensagens(x["pergunta"], enviados, a.instrucao))
        r = ler(texto, enviados, exigir_trecho=a.instrucao != "1")
        return {"id": x["id"], "conjunto": x["conjunto"], "tipo": x["tipo"], "pergunta": x["pergunta"],
                "esperado": "" if a.sem_documento else x["resposta"], "documentos": x["documentos"],
                "enviados": ";".join(ids), "achou": int(any(d in ids for d in certos)) if certos else "",
                "sabe": int(r["sabe"]), "resposta": r["resposta"], "fonte": r["fonte"], "trecho": r["trecho"],
                "fonte_certa": int(r["fonte"] in certos) if r["sabe"] else "", "motivo": r["motivo"], "tokens": tokens}

    with ThreadPoolExecutor(4) as grupo:
        saida = list(grupo.map(uma, linhas))
    with open(arquivo, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(saida[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(saida)
    com = [x for x in saida if x["esperado"]]
    sem = [x for x in saida if not x["esperado"]]
    print(f"{a.saida}: respondeu {sum(x['sabe'] for x in com)} de {len(com)}, com fonte certa em "
          f"{sum(x['fonte_certa'] == 1 for x in com)}; recusou {sum(not x['sabe'] for x in sem)} de {len(sem)} "
          f"sem resposta; {sum(x['tokens'] for x in saida)} tokens; "
          f"barradas pelo código: {[(x['id'], x['motivo']) for x in saida if x['motivo']]}")


if __name__ == "__main__":
    main()
