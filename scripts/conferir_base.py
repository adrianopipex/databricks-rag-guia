"""Confere documentos e perguntas e gera o arquivo de revisão. Uso: python scripts/conferir_base.py"""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PRIMEIRAS = {"direta": 10, "outras_palavras": 8, "desatualizado": 4, "sem_resposta": 8}
# "final" foi usado no primeiro teste; "final2" é o teste da correção das recusas
TIPOS = {
    "ajuste": PRIMEIRAS, "final": PRIMEIRAS, "reforco": {"sem_resposta": 6},
    "final2": {"direta": 6, "sim_nao": 12, "outras_palavras": 2, "desatualizado": 2, "sem_resposta": 8},
}
NOMES = {
    "direta": "Resposta em um documento", "outras_palavras": "Escrita com outras palavras",
    "sim_nao": "Pergunta de sim ou não",
    "desatualizado": "Existe uma versão antiga", "sem_resposta": "Sem resposta: o certo é dizer que não sabe",
}


def ler_documentos():
    docs = {}
    for arquivo in sorted((RAIZ / "documentos").glob("*.md")):
        _, cabecalho, corpo = arquivo.read_text(encoding="utf-8").split("---\n", 2)
        d = dict(re.findall(r'^(\w+): "?(.*?)"?$', cabecalho, re.M))
        d["texto"] = corpo.strip()
        assert d["id"] == arquivo.stem, f"{arquivo.name}: id diferente do nome"
        docs[d["id"]] = d
    return docs


def ler_perguntas():
    with open(RAIZ / "data" / "perguntas.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def conferir(docs, perguntas):
    erros = []
    for d in docs.values():
        antigo = d["situacao"] == "substituido"
        novo = docs.get(d.get("substituido_por"))
        if antigo and not (novo and novo["situacao"] == "vigente" and novo["data"] > d["data"]):
            erros.append(f"{d['id']}: versão nova não encontrada ou com data anterior")
    for (conjunto, tipo), q in Counter((p["conjunto"], p["tipo"]) for p in perguntas).items():
        if TIPOS.get(conjunto, {}).get(tipo) != q:
            erros.append(f"{conjunto}/{tipo}: {q} perguntas")
    if len({p["pergunta"].casefold() for p in perguntas}) != len(perguntas):
        erros.append("há perguntas repetidas")
    substitutos = {d.get("substituido_por") for d in docs.values()} - {None}
    for p in perguntas:
        fontes = [x for x in p["documentos"].split(";") if x]
        if p["tipo"] == "sem_resposta":
            if fontes or p["resposta"] or p["trecho"]:
                erros.append(f"{p['id']}: sem_resposta não pode ter resposta nem fonte")
            continue
        for f in fontes:
            if f not in docs or docs[f]["situacao"] != "vigente":
                erros.append(f"{p['id']}: fonte {f} não existe ou não está vigente")
        if not fontes or fontes[0] not in docs:
            erros.append(f"{p['id']}: sem fonte principal")
            continue
        if not p["trecho"] or p["trecho"].casefold() not in docs[fontes[0]]["texto"].casefold():
            erros.append(f"{p['id']}: trecho não está em {fontes[:1]}")
        iguais = [d["id"] for d in docs.values() if p["trecho"].casefold() in d["texto"].casefold()]
        if set(iguais) - set(fontes):
            erros.append(f"{p['id']}: o trecho também está em {set(iguais) - set(fontes)}")
        if (p["tipo"] == "desatualizado") != (fontes[0] in substitutos):
            erros.append(f"{p['id']}: tipo não combina com a fonte")
    # o mesmo trecho não pode aparecer em dois conjuntos
    trechos = [(p["trecho"], p["conjunto"]) for p in perguntas if p["trecho"]]
    if len({x for x, _ in trechos}) != len({par for par in trechos}):
        erros.append("trecho repetido entre conjuntos")
    return erros


def revisao(perguntas):
    linhas = ["# Revisão das perguntas", "",
              "Confira se a resposta está certa e se a pergunta parece algo que um colega faria.", ""]
    for conjunto, titulo in (("ajuste", "Para ajustar"), ("final", "Primeiro teste final, já usado"),
                              ("reforco", "Reforço do ajuste"), ("final2", "Segundo teste final")):
        linhas += [f"## {titulo}", ""]
        for tipo, nome in NOMES.items():
            if tipo not in TIPOS[conjunto]:
                continue
            linhas += [f"### {nome}", "", "| Nº | Pergunta | Resposta esperada | Fonte ou observação |", "|---|---|---|---|"]
            for p in perguntas:
                if (p["conjunto"], p["tipo"]) == (conjunto, tipo):
                    fontes = ", ".join(f"[{f}](documentos/{f}.md)" for f in p["documentos"].split(";") if f)
                    detalhe = ". ".join(x for x in (fontes, p["observacao"]) if x)
                    linhas.append(f"| {p['id']} | {p['pergunta']} | {p['resposta'] or 'Não está nos documentos'} | {detalhe} |")
            linhas.append("")
    (RAIZ / "revisao_perguntas.md").write_text("\n".join(linhas), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    docs, perguntas = ler_documentos(), ler_perguntas()
    erros = conferir(docs, perguntas)
    print(f"{len(docs)} documentos ({sum(d['situacao'] == 'substituido' for d in docs.values())} antigos), {len(perguntas)} perguntas")
    print("\n".join(erros) or "Tudo certo: toda resposta tem um trecho em documento vigente.")
    if not erros:
        revisao(perguntas)
    sys.exit(bool(erros))
