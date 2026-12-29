import re
from datetime import date
from pathlib import Path

import streamlit as st

import servico

LOGO = str(Path(__file__).parent / "logo.svg")
EXEMPLOS = [
    "Posso montar um relatório lendo direto da bronze?",
    "Quantos dias sem comprar fazem um cliente deixar de ser ativo?",
    "Qual é o telefone do plantão de dados?",
]

st.set_page_config(page_title="Guia", page_icon=LOGO, layout="centered")
# Texto escuro no botão dourado e frase copiada em destaque: o padrão do tema fica difícil de ler
st.html("""<style>
[data-testid="stFormSubmitButton"] button, [data-testid="stFormSubmitButton"] button p {color: #0E1B2A; font-weight: 600}
[data-testid="stMarkdownContainer"] blockquote {border-left: 4px solid #E5B54A; color: #FFFFFF; opacity: 1}
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {color: #C9D5E1; opacity: 1}
[data-testid="InputInstructions"] {display: none}  /* dica fixa em inglês */
</style>""")


def puro(texto):
    """Mostra o texto como ele é: sem isso, R$ vira fórmula e _arquivo_ vira itálico."""
    return re.sub(r"([\\`*_{}\[\]()#+\-.!|<>$~:])", r"\\\1", str(texto))


def data_br(valor):
    try:
        return date.fromisoformat(str(valor)[:10]).strftime("%d/%m/%Y")
    except ValueError:
        return str(valor)


# Repetir a mesma pergunta não gasta cota de novo
@st.cache_data(ttl=3600, max_entries=200, show_spinner="Procurando nos documentos...")
def responder(pergunta):
    return servico.responder(pergunta)


def usar_exemplo(texto):
    st.session_state["pergunta"] = texto
    st.session_state["feita"] = texto


def perguntar():
    st.session_state["feita"] = " ".join(st.session_state["pergunta"].split())


def mostrar(r):
    if r["sabe"]:
        fonte = next(d for d in r["documentos"] if d["id"] == r["fonte"])
        with st.container(border=True):
            st.markdown(f"#### {puro(r['resposta'])}")
            st.caption("Frase do documento que sustenta a resposta")
            st.markdown(f"> {puro(' '.join(r['trecho'].split()))}")
            st.caption(f"Fonte: **{puro(fonte['titulo'])}** · versão {int(fonte['versao'])} · {data_br(fonte['data'])}")
        st.caption("A resposta foi escrita por um modelo de IA e pode ter erros. Compare com a frase antes de usar.")
    else:
        with st.container(border=True):
            st.subheader("Não encontrei essa resposta nos documentos", anchor=False)
            if r["motivo"]:
                st.write("O modelo sugeriu uma resposta, mas ela não pôde ser confirmada na fonte. Por isso, não é mostrada.")
            st.write("Tente perguntar com outras palavras ou fale com o time responsável pelos dados.")
    if r["documentos"]:
        with st.expander(f"Documentos consultados ({len(r['documentos'])})"):
            for d in r["documentos"]:
                st.markdown(f"**{puro(d['titulo'])}** · versão {int(d['versao'])} · {data_br(d['data'])}")
                corpo = re.sub(r"^# .*\n+", "", d["texto"])
                st.markdown("\n\n".join(puro(p) for p in corpo.split("\n") if p.strip()))
                st.divider()


coluna_logo, coluna_titulo = st.columns([1, 7], vertical_alignment="center")
coluna_logo.image(LOGO, width=76)
coluna_titulo.title("Guia", anchor=False)
coluna_titulo.caption("Pergunte sobre os dados da empresa. O Guia mostra a fonte e diz quando não sabe.")

with st.form("pergunta_form", border=False):
    st.text_input("Sua pergunta", key="pergunta", max_chars=300, placeholder="Ex.: o valor do pedido já inclui o frete?")
    st.form_submit_button("Perguntar", type="primary", on_click=perguntar)

if not st.session_state.get("feita"):
    st.caption("Ou comece por um exemplo")
    for i, exemplo in enumerate(EXEMPLOS):
        st.button(exemplo, key=f"exemplo_{i}", on_click=usar_exemplo, args=(exemplo,), width="stretch")
else:
    try:
        mostrar(responder(st.session_state["feita"]))
    except Exception as erro:
        print(f"Falha ao responder: {erro!r}")
        st.error("Não foi possível consultar agora. Tente de novo em alguns minutos. Se continuar, veja os logs do app.")

st.caption("Projeto de estudo, com empresa e documentos fictícios. O app não grava as perguntas.")
