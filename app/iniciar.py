"""Inicia o app com a página declarada em português.

O Streamlit envia a página como inglês (lang="en"). Com isso, o Chrome "traduz" o português
e muda o texto dos documentos, e a frase copiada deixaria de bater com a fonte.
"""
import sys
from pathlib import Path

import streamlit
from streamlit.web import cli


def declarar_portugues(pagina):
    html = pagina.read_text(encoding="utf-8")
    novo = html.replace('<html lang="en">', '<html lang="pt-BR" translate="no" class="notranslate">')
    if novo != html:
        pagina.write_text(novo, encoding="utf-8")
    return 'lang="pt-BR"' in novo


if __name__ == "__main__":
    if not declarar_portugues(Path(streamlit.__file__).parent / "static" / "index.html"):
        print("AVISO: idioma da página não ajustado; o navegador pode traduzir os documentos")
    sys.argv = ["streamlit", "run", str(Path(__file__).parent / "app.py"), *sys.argv[1:]]
    sys.exit(cli.main())
