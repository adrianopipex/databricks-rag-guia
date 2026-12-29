import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(RAIZ), str(RAIZ / "scripts"), str(RAIZ / "databricks"), str(RAIZ / "app")]

from comparar_buscas import somar
from resposta import ler, mensagens


class Testes(unittest.TestCase):
    docs = [{"id": "a", "texto": "O frete já está incluído no valor."}, {"id": "b", "texto": "Outro texto."}]

    def test_resposta_com_trecho_conferido(self):
        r = ler('```json\n{"trecho": "o frete já está incluído", "fonte": "a", "sabe": true, "resposta": "Sim."}\n```', self.docs)
        self.assertEqual((r["sabe"], r["resposta"], r["fonte"]), (True, "Sim.", "a"))

    def test_problemas_viram_nao_sabe(self):
        for texto in ("texto solto", "[1]", '{"sabe": true, "resposta":', '{"sabe": "true", "resposta": "x", "fonte": "a"}',
                      '{"sabe": true, "resposta": "x", "fonte": "inventada", "trecho": "o frete já está"}',
                      '{"sabe": true, "resposta": "", "fonte": "a", "trecho": "o frete já está"}',
                      '{"sabe": true, "resposta": "x", "fonte": "a", "trecho": "o frete é grátis"}',
                      '{"sabe": true, "resposta": "x", "fonte": "b", "trecho": "o frete já está"}',
                      '{"sabe": true, "resposta": "x", "fonte": "a", "trecho": ""}'):
            r = ler(texto, self.docs)
            self.assertFalse(r["sabe"], texto)
            self.assertTrue(r["motivo"], texto)
        self.assertEqual(ler('{"sabe": false}', self.docs)["motivo"], "")

    def test_mensagens_levam_documento_e_pergunta(self):
        m = mensagens("tem frete?", [{"id": "a", "texto": "inclui frete"}])
        self.assertIn('id="a"', m[1]["content"])
        self.assertIn("tem frete?", m[1]["content"])

    def test_soma_premia_quem_esta_nas_duas(self):
        self.assertEqual(somar(["a", "b"], ["b", "c"])[0], "b")


if __name__ == "__main__":
    unittest.main()
