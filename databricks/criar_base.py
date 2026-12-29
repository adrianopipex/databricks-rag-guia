"""Cria no Databricks as tabelas e a busca vetorial do Guia. Pode ser executado de novo sem duplicar.

  python databricks/criar_base.py endpoint --perfil PERFIL   endpoint de busca
  python databricks/criar_base.py tabelas  --perfil PERFIL   schema e tabelas documentos e perguntas
  python databricks/criar_base.py indice   --perfil PERFIL   índice, ou nova sincronização se ele já existe
  python databricks/criar_base.py situacao --perfil PERFIL   só leitura
"""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
from conferir_base import conferir, ler_documentos, ler_perguntas

ESQUEMA = "workspace.guia"
ENDPOINT = "guia-busca"
INDICE = f"{ESQUEMA}.documentos_indice"
MODELO = "databricks-qwen3-embedding-0-6b"


def cli():
    pacotes = Path.home() / "AppData/Local/Microsoft/WinGet/Packages"
    achado = shutil.which("databricks") or next(pacotes.glob("Databricks.DatabricksCLI*/databricks.exe"), None)
    return str(achado) if achado else sys.exit("Databricks CLI não encontrado")


def rodar(perfil, *argumentos, corpo=None, aceita_erro=False, limite=100):
    with tempfile.TemporaryDirectory() as pasta:
        extra = []
        if corpo is not None:
            arquivo = Path(pasta) / "corpo.json"
            arquivo.write_text(json.dumps(corpo), encoding="utf-8")
            extra = ["--json", f"@{arquivo}"]
        r = subprocess.run([cli(), *argumentos, *extra, "--profile", perfil, "-o", "json"],
                           capture_output=True, text=True, encoding="utf-8", timeout=limite)
    if r.returncode:
        if aceita_erro and ("not exist" in r.stderr.lower() or "not found" in r.stderr.lower()):
            return None
        sys.exit(f"{' '.join(argumentos[:3])}: {r.stderr.strip()[:800]}")
    return json.loads(r.stdout) if r.stdout.strip() else {}


def sql(perfil, comando, **valores):
    warehouse = rodar(perfil, "warehouses", "list")[0]["id"]
    d = rodar(perfil, "api", "post", "/api/2.0/sql/statements", corpo={
        "warehouse_id": warehouse, "statement": comando, "wait_timeout": "50s",
        "parameters": [{"name": k, "value": v, "type": "STRING"} for k, v in valores.items()]})
    fim = time.time() + 90
    while d["status"]["state"] in ("PENDING", "RUNNING") and time.time() < fim:
        time.sleep(3)
        d = rodar(perfil, "api", "get", f"/api/2.0/sql/statements/{d['statement_id']}")
    if d["status"]["state"] != "SUCCEEDED":
        sys.exit(f"SQL não concluído: {d['status']}")
    return d.get("result", {}).get("data_array", [])


def tabelas(perfil):
    docs, perguntas = ler_documentos(), ler_perguntas()
    erros = conferir(docs, perguntas)
    if erros:
        sys.exit("Corrija a base antes de enviar:\n" + "\n".join(erros))
    campos = ["id", "titulo", "tipo", "versao", "data", "situacao", "substituido_por", "texto"]
    dados = {
        "documentos": (
            [{c: d.get(c) for c in campos} for d in docs.values()],
            "id STRING NOT NULL, titulo STRING, tipo STRING, versao INT, data DATE, situacao STRING, "
            "substituido_por STRING, texto STRING",
            "SELECT d.id, d.titulo, d.tipo, CAST(d.versao AS INT), CAST(d.data AS DATE), d.situacao, "
            "d.substituido_por, d.texto",
            campos),
        "perguntas": (
            perguntas,
            "id INT NOT NULL, conjunto STRING, tipo STRING, pergunta STRING, resposta STRING, documentos STRING, "
            "trecho STRING, observacao STRING",
            "SELECT CAST(d.id AS INT), d.conjunto, d.tipo, d.pergunta, d.resposta, d.documentos, d.trecho, d.observacao",
            list(perguntas[0])),
    }
    sql(perfil, f"CREATE SCHEMA IF NOT EXISTS {ESQUEMA} COMMENT 'Projeto Guia: RAG com avaliação, dados fictícios'")
    for nome, (linhas, colunas, selecao, nomes) in dados.items():
        # o índice acompanha as mudanças da tabela pelo Change Data Feed
        sql(perfil, f"CREATE TABLE IF NOT EXISTS {ESQUEMA}.{nome} ({colunas}) "
                    "TBLPROPERTIES (delta.enableChangeDataFeed = true)")
        formato = "array<struct<" + ",".join(f"{n}:string" for n in nomes) + ">>"
        sql(perfil, f"INSERT OVERWRITE {ESQUEMA}.{nome} {selecao} "
                    f"FROM (SELECT explode(from_json(:dados, '{formato}')) AS d)",
            dados=json.dumps(linhas, ensure_ascii=False))
        print(nome, sql(perfil, f"SELECT count(*), count(DISTINCT id) FROM {ESQUEMA}.{nome}")[0], "esperado", len(linhas))


def endpoint(perfil):
    if rodar(perfil, "vector-search-endpoints", "get-endpoint", ENDPOINT, aceita_erro=True) is None:
        rodar(perfil, "vector-search-endpoints", "create-endpoint", ENDPOINT, "STANDARD", "--no-wait")
        print("endpoint pedido")
    situacao(perfil)


def indice(perfil):
    if rodar(perfil, "vector-search-indexes", "get-index", INDICE, aceita_erro=True) is None:
        rodar(perfil, "vector-search-indexes", "create-index", corpo={
            "name": INDICE, "endpoint_name": ENDPOINT, "primary_key": "id", "index_type": "DELTA_SYNC",
            "delta_sync_index_spec": {
                "source_table": f"{ESQUEMA}.documentos", "pipeline_type": "TRIGGERED",
                "embedding_source_columns": [{"name": "texto", "embedding_model_endpoint_name": MODELO}],
                "columns_to_sync": ["id", "titulo", "situacao", "versao", "data", "texto"]}})
        print("índice pedido")
    else:
        rodar(perfil, "vector-search-indexes", "sync-index", INDICE)
        print("sincronização pedida")
    situacao(perfil)


def situacao(perfil):
    e = rodar(perfil, "vector-search-endpoints", "get-endpoint", ENDPOINT, aceita_erro=True)
    print("endpoint:", e and e.get("endpoint_status"))
    i = rodar(perfil, "vector-search-indexes", "get-index", INDICE, aceita_erro=True)
    print("índice:", i and {k: i.get("status", {}).get(k) for k in ("ready", "indexed_row_count", "message")})


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("passo", choices=["endpoint", "tabelas", "indice", "situacao"])
    p.add_argument("--perfil", required=True)
    a = p.parse_args()
    globals()[a.passo](a.perfil)
