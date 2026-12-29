"""Busca os documentos e pede a resposta ao modelo. Só leitura: nenhuma pergunta é gravada pelo app."""
import json
import os
from functools import lru_cache

import resposta

INDICE = os.getenv("INDICE", "workspace.guia.documentos_indice")
MODELO = os.getenv("MODELO", resposta.MODELO)
COLUNAS = ["id", "titulo", "versao", "data", "texto"]


@lru_cache(maxsize=1)
def _cliente():
    from databricks.sdk import WorkspaceClient
    from databricks.sdk.core import Config

    # A identidade do app é encontrada sozinha: sem senha no código
    return WorkspaceClient(config=Config(http_timeout_seconds=30, retry_timeout_seconds=60))


def _enviar(caminho, corpo):
    return _cliente().api_client.do("POST", caminho, body=corpo)


def buscar(pergunta):
    d = _enviar(f"/api/2.0/vector-search/indexes/{INDICE}/query", {
        "query_text": pergunta, "query_type": "HYBRID", "columns": COLUNAS,
        "num_results": resposta.QUANTOS, "filters_json": json.dumps({"situacao": "vigente"})})
    # cada linha traz as colunas pedidas e, no fim, a pontuação
    return [dict(zip(COLUNAS, linha)) for linha in d.get("result", {}).get("data_array") or []]


def responder(pergunta):
    documentos = buscar(pergunta)
    if not documentos:
        return {"sabe": False, "resposta": "", "fonte": "", "trecho": "", "motivo": "", "documentos": []}
    d = _enviar(f"/serving-endpoints/{MODELO}/invocations", {
        "messages": resposta.mensagens(pergunta, documentos), "max_tokens": 400, "temperature": 0})
    texto = d["choices"][0]["message"]["content"] or ""
    return resposta.ler(texto, documentos) | {"documentos": documentos}
