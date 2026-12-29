"""Uso: python -m unittest discover tests"""
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(RAIZ), str(RAIZ / "scripts")]

from conferir_base import conferir, ler_documentos, ler_perguntas
from guia.busca_palavras import Busca, palavras
from medir_palavras import posicao, versoes


class Testes(unittest.TestCase):
    def test_base_sem_erros(self):
        self.assertEqual(conferir(ler_documentos(), ler_perguntas()), [])

    def test_palavras(self):
        self.assertEqual(palavras("Quais são os valores das devoluções?"), ["sao", "valor", "devolucao"])
        self.assertEqual(palavras("valor_total"), ["valor", "total"])

    def test_ordem_e_sem_palavra_em_comum(self):
        b = Busca([{"id": "a", "texto": "frete do pedido"}, {"id": "b", "texto": "cadastro de cliente"}])
        self.assertEqual([d for d, _ in b.procurar("o pedido tem frete?")], ["a"])
        self.assertEqual(b.procurar("xadrez"), [])

    def test_posicao(self):
        self.assertEqual(posicao(["b"], [("a", 2), ("b", 1)]), 2)
        self.assertEqual(posicao(["c"], [("a", 2)]), 0)

    def test_vigentes_nao_devolve_versao_antiga(self):
        docs = ler_documentos()
        antigos = {d["id"] for d in docs.values() if d["situacao"] == "substituido"}
        achados = {d for d, _ in versoes(docs)["vigentes"].procurar("cliente ativo pedido acesso quarentena", 99)}
        self.assertTrue(achados)
        self.assertFalse(achados & antigos)


if __name__ == "__main__":
    unittest.main()
