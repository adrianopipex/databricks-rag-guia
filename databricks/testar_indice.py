"""Testa o índice com poucas perguntas de ajuste. Uso: python databricks/testar_indice.py --perfil PERFIL

Confere se o índice responde, se o filtro tira os documentos antigos e se a busca mista funciona.
A comparação completa entre as versões é outra etapa.
"""
import argparse
import json
import sys

from criar_base import INDICE, ler_documentos, ler_perguntas, rodar

PERGUNTAS = ["15", "17", "18", "20"]


def buscar(perfil, pergunta, modo="ANN", so_vigentes=True, quantos=3):
    corpo = {"query_text": pergunta, "columns": ["id", "situacao"], "num_results": quantos, "query_type": modo}
    if so_vigentes:
        corpo["filters_json"] = json.dumps({"situacao": "vigente"})
    # o comando query-index do CLI 1.33.0 falhou ao ler a resposta; a API direta funciona
    d = rodar(perfil, "api", "post", f"/api/2.0/vector-search/indexes/{INDICE}/query", corpo=corpo)
    # a última coluna é a pontuação
    return [(linha[0], linha[1], float(linha[-1])) for linha in d.get("result", {}).get("data_array", [])]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("--perfil", required=True)
    perfil = p.parse_args().perfil
    docs = ler_documentos()
    perguntas = {x["id"]: x for x in ler_perguntas() if x["conjunto"] == "ajuste"}
    falhas = []
    for i in PERGUNTAS:
        x = perguntas[i]
        print(f"[{i}] {x['pergunta']}\n  certo: {x['documentos']}")
        for nome, modo, filtro in (("vetorial", "ANN", True), ("mista", "HYBRID", True), ("vetorial sem filtro", "ANN", False)):
            achados = buscar(perfil, x["pergunta"], modo, filtro)
            print(f"  {nome}: " + ", ".join(f"{d} ({n:.3f})" for d, _, n in achados))
            if len(achados) != 3 or any(d not in docs or docs[d]["situacao"] != s for d, s, _ in achados):
                falhas.append(f"{i}/{nome}: resultado incompleto ou diferente dos arquivos")
            if filtro and any(s != "vigente" for _, s, _ in achados):
                falhas.append(f"{i}/{nome}: trouxe documento antigo com o filtro ligado")
    print("\n" + ("\n".join(falhas) or "Índice respondendo e filtro funcionando."))
    sys.exit(bool(falhas))


if __name__ == "__main__":
    main()
