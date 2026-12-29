"""Testa o app sem chamar o Databricks. Precisa do streamlit instalado."""
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

RAIZ = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(RAIZ / "app")]

import servico
import streamlit as st
from streamlit.testing.v1 import AppTest

LINHA = ["doc-a", "Regras de vip", 2.0, "2026-05-10", "# Regras de vip\n\nÉ vip quem gasta mais de R$ 5.000 por ano, e não R$ 500.", 0.9]


def falso(modelo, linhas=(LINHA,)):
    def enviar(caminho, corpo):
        if caminho.endswith("/query"):
            assert json.loads(corpo["filters_json"]) == {"situacao": "vigente"}
            return {"result": {"data_array": list(linhas)}}
        return {"choices": [{"message": {"content": modelo}}]}
    return enviar


CERTA = json.dumps({"trecho": "É vip quem gasta mais de R$ 5.000 por ano", "fonte": "doc-a", "sabe": True,
                    "resposta": "Precisa gastar mais de R$ 5.000 por ano."})


class Testes(unittest.TestCase):
    def setUp(self):
        st.cache_data.clear()

    def perguntar(self, enviar, texto="Quem é vip?"):
        with patch.object(servico, "_enviar", enviar):
            app = AppTest.from_file(str(RAIZ / "app" / "app.py"), default_timeout=20).run()
            app.text_input[0].set_value(texto)
            app.button[0].click().run()
        self.assertFalse(app.exception)
        return app

    def tudo(self, app):
        return " ".join(str(e.value) for g in (app.subheader, app.markdown, app.caption, app.error) for e in g)

    def test_abre_sem_consultar(self):
        with patch.object(servico, "_enviar", side_effect=AssertionError("não devia consultar")):
            app = AppTest.from_file(str(RAIZ / "app" / "app.py"), default_timeout=20).run()
        self.assertFalse(app.exception)
        self.assertEqual(len(app.button), 4)

    def test_resposta_com_frase_e_fonte(self):
        texto = self.tudo(self.perguntar(falso(CERTA)))
        self.assertIn("R\\$ 5\\.000", texto)
        self.assertIn("Regras de vip", texto)
        self.assertIn("versão 2 · 10/05/2026", texto)

    def test_nao_sabe(self):
        self.assertIn("Não encontrei", self.tudo(self.perguntar(falso('{"sabe": false}'))))

    def test_frase_inventada_nao_aparece(self):
        texto = self.tudo(self.perguntar(falso(CERTA.replace("mais de R$ 5.000 por ano\"", "só R$ 10 por mês\""))))
        self.assertIn("não pôde ser confirmada", texto)
        self.assertNotIn("Precisa gastar", texto)

    def test_sem_documentos(self):
        self.assertIn("Não encontrei", self.tudo(self.perguntar(falso(CERTA, ()))))

    def test_falha_mostra_aviso_simples(self):
        def quebra(*_):
            raise RuntimeError("detalhe interno")
        texto = self.tudo(self.perguntar(quebra))
        self.assertIn("Não foi possível consultar", texto)
        self.assertNotIn("detalhe interno", texto)

    def test_mesma_pergunta_nao_consulta_de_novo(self):
        chamadas = []
        def conta(caminho, corpo):
            chamadas.append(caminho)
            return falso(CERTA)(caminho, corpo)
        self.perguntar(conta)
        self.perguntar(conta, "  Quem é   vip? ")
        self.assertEqual(len(chamadas), 2)

    def test_exemplo_e_pergunta_vazia(self):
        with patch.object(servico, "_enviar", falso(CERTA)):
            app = AppTest.from_file(str(RAIZ / "app" / "app.py"), default_timeout=20).run()
            app.button[0].click().run()
            self.assertEqual(len(app.button), 4)
            app.button(key="exemplo_0").click().run()
        self.assertFalse(app.exception)
        self.assertIn("Precisa gastar", self.tudo(app))


if __name__ == "__main__":
    unittest.main()
