import streamlit as st
import json
import os
from datetime import date  

st.image(".\logo\logo.jpeg",width=200)

st.set_page_config(page_title="Criar Perfil", page_icon="👤")

FILE_PERFIL = "perfil.json"
FILE_HISTORICO = "historico.json"

def adicionar_ao_historico(perfil):
    historico = carregar_json(FILE_HISTORICO)
    if not historico:
        historico = []
    historico.append(perfil)
    salvar_json(FILE_HISTORICO, historico)

def salvar_json(arquivo, dados):
    with open(arquivo, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)

def carregar_json(arquivo):
    if os.path.exists(arquivo):
        with open(arquivo, "r", encoding="utf-8") as f:
            return json.load(f)
    return None

def calcular_imc(peso, altura):
    if altura > 0:
        return round(peso / (altura ** 2), 2)
    return 0

perfil_salvo = carregar_json(FILE_PERFIL)

st.title("👤 Criador de Perfil com IMC e Data")

with st.form("form_perfil"):
    nome = st.text_input("Nome", value=perfil_salvo.get("nome", "") if perfil_salvo else "")
    idade = st.number_input("Idade", min_value=0, max_value=120, value=perfil_salvo.get("idade", 0) if perfil_salvo else 0)
    peso = st.number_input("Peso (kg)", min_value=0.0, value=perfil_salvo.get("peso", 0.0) if perfil_salvo else 0.0)
    altura = st.number_input("Altura (m)", min_value=0.0, value=perfil_salvo.get("altura", 0.0) if perfil_salvo else 0.0)

    enviado = st.form_submit_button("Gerar Perfil")
    
if enviado:
    imc = calcular_imc(peso, altura)
    if imc < 18.5:
        st.info ("Abaixo do peso")
        st.info ("DICA: Invista em proteína 😎")
        st.info("SUGESTÃO DE ROTINA: Faça de cinco a seis refeições por dia, em quantidades controladas" \
        " e treine de três a quatro dias por semana.")
    elif 18.5 <= imc <= 24.9:
        st.info ("Peso ideal")
        st.info("DICA: Manter a alimentação equilibrada 😊")
        st.info("SUGESTÃO DE ROTINA: Faça ao menos três refeições principais e treine" \
        " cinco dias por semana.")
    elif 25.0 <= imc <= 29.9:
        st.info ("Levemente acima do peso")
        st.info ("DICA: Faça pequenos ajustes nas suas porções de comida 😉")
        st.info("SUGESTÃO DE ROTINA: Faça cardio três dias por semana, por" \
        " exemplo trinta minutos de caminhada.")
    elif 30.0 <= imc <= 34.9:
        st.info ("Obesidade grau I")
        st.info ("DICA: Se hidrate e não tenha medo de começar a academia 😁")
        st.info("SUGESTÃO DE ROTINA: Faça refeições leves a cada três ou quatro horas.")
    elif 35.0 <= imc <= 39.9:
        st.info ("Obesidade grau II")
        st.info ("DICA: Consulte um médico e faça exercicios físicos adaptados 🤞")
        st.info("SUGESTÃO DE ROTINA: Faça exercícios aeróbicos seguros, até cinco vezes por semana.")
    else:
        st.info("Obesidade grau III")
        st.info ("DICA:Consulte um médico e avalie sua situação ❤️ ")
        st.info("SUGESTÃO DE ROTINA: Faça acompanhamento com um nutricionista e treinos básicos até três vezes por semana.")

    perfil = {
        "nome": nome,
        "idade": idade,
        "peso": peso,
        "altura": altura,
        "imc": imc,
        "data": str(date.today())  
    }

    salvar_json(FILE_PERFIL, perfil)
    adicionar_ao_historico(perfil)

    st.success("Perfil salvo e adicionado ao histórico com sucesso!")
    perfil_salvo = perfil 

if perfil_salvo:
    st.header("📄 Perfil Atual")
    st.write(f"**Nome:** {perfil_salvo['nome']}")
    st.write(f"**Idade:** {perfil_salvo['idade']}")
    st.write(f"**Peso:** {perfil_salvo['peso']} kg")
    st.write(f"**Altura:** {perfil_salvo['altura']} m")
    st.write(f"### 🧮 IMC: **{perfil_salvo['imc']}**")
    st.write(f"📅 **Data do registro:** {perfil_salvo['data']}")

st.session_state['Historico'] = [perfil_salvo]