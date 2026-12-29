"""Busca por palavra-chave (BM25), só com a biblioteca padrão."""
import math
import re
import unicodedata
from collections import Counter

# Palavras que aparecem em quase toda pergunta e não ajudam a encontrar o documento
VAZIAS = set(
    "a ao aos as com como da das de do dos e ela ele em essa esse esta este eu foi ha isso ja la mais mas me meu "
    "meus minha minhas na nas no nos o onde os ou para pela pelo por posso preciso qual quais quando quanto quantos "
    "quantas que quem quero se sem ser sua seu so tem um uma vejo".split()
)


def palavras(texto, simplificar=True):
    texto = texto.casefold()
    if not simplificar:
        return re.findall(r"\w+", texto)
    texto = "".join(c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c))
    # valor_total também vira valor e total
    return [raiz(p) for p in re.findall(r"[a-z0-9]+", texto) if p not in VAZIAS]


def raiz(p):
    """Corte simples de plural: clientes e cliente, versoes e versao."""
    if len(p) <= 3 or not p.endswith("s"):
        return p
    if p.endswith("oes"):
        return p[:-3] + "ao"
    if p.endswith("ais"):
        return p[:-3] + "al"
    if p.endswith("eis"):
        return p[:-3] + "el"
    if p.endswith(("res", "zes")):
        return p[:-2]
    return p[:-1]


class Busca:
    def __init__(self, documentos, simplificar=True, k1=1.5, b=0.75):
        self.simplificar, self.k1, self.b = simplificar, k1, b
        self.ids = [d["id"] for d in documentos]
        self.contagem = [Counter(palavras(d["texto"], simplificar)) for d in documentos]
        self.tamanho = [sum(c.values()) for c in self.contagem]
        self.media = sum(self.tamanho) / len(documentos)
        em_quantos = Counter(p for c in self.contagem for p in c)
        n = len(documentos)
        self.peso = {p: math.log(1 + (n - q + 0.5) / (q + 0.5)) for p, q in em_quantos.items()}

    def procurar(self, pergunta, quantos=5):
        """Lista de (id, pontos), do mais para o menos parecido. Só entra quem tem alguma palavra em comum."""
        termos = set(palavras(pergunta, self.simplificar))
        achados = []
        for i, c in enumerate(self.contagem):
            escala = self.k1 * (1 - self.b + self.b * self.tamanho[i] / self.media)
            pontos = sum(self.peso[t] * c[t] * (self.k1 + 1) / (c[t] + escala) for t in termos if t in c)
            if pontos > 0:
                achados.append((self.ids[i], pontos))
        return sorted(achados, key=lambda x: (-x[1], x[0]))[:quantos]
