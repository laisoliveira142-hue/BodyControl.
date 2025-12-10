import streamlit as st
import json
from datetime import date
import os

st.image(".\logo\logo.jpeg",width=200)
st.set_page_config(page_title="Historico", page_icon="👤")
FILE_HISTORICO = "historico.json"

def salvar_json(arquivo, dados):
    with open(arquivo, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)
def carregar_json(arquivo):
    if os.path.exists(arquivo):
        with open(arquivo, "r", encoding="utf-8") as f:
            return json.load(f)
    return None

def adicionar_ao_historico(perfil):
    historico = carregar_json(FILE_HISTORICO)
    if not historico:
        historico = []
    historico.append(perfil)
    salvar_json(FILE_HISTORICO, historico)

def limpar_historico():
    if os.path.exists(FILE_HISTORICO):
        os.remove(FILE_HISTORICO)

historico = carregar_json(FILE_HISTORICO) or []
st.header("📜 Histórico de Perfis")

if st.button("🗑️ Limpar Histórico"):
    limpar_historico()
    historico = []
    st.warning("Histórico apagado com sucesso!")
    st.rerun()

if historico:
    for i, item in enumerate(historico, start=1):
        st.markdown(f"""
        **#{i} — {item['nome']}**
        - Idade: {item['idade']}
        - Peso: {item['peso']} kg
        - Altura: {item['altura']} m
        - **IMC: {item['imc']}**
        - 📅 Data: {item['data']}
        """)
else:
    st.info("Nenhum perfil registrado no histórico ainda.")
