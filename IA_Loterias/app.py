DADOS_LOTOFACIL = "dados/lotofacil.csv"
DADOS_MEGA = "dados/mega.csv"
DADOS_QUINA = "dados/quina.csv"

import streamlit as st
import json
import os
from datetime import datetime

from IA.gerador_lotofacil import carregar_dados_lotofacil, gerar_lotofacil_inteligente
from IA.gerador_mega import carregar_dados_mega, gerar_mega_inteligente
from IA.gerador_quina import carregar_dados_quina, gerar_quina_inteligente

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="NL LOTTO",
    page_icon="🎰",
    layout="wide"
)

# Caminhos dos dados
DADOS_LOTOFACIL = "dados/lotofacil.csv"
DADOS_MEGA = "dados/mega.csv"
DADOS_QUINA = "dados/quina.csv"

USERS_FILE = "usuarios.json"
HIST_DIR = "historico"

if not os.path.exists(HIST_DIR):
    os.makedirs(HIST_DIR)

if not os.path.exists(USERS_FILE):
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump({}, f)

# ---------------- ESTILO ----------------
st.markdown("""
<style>
.bola {
    display: inline-block;
    background-color: #1f2933;
    color: white;
    padding: 10px 14px;
    margin: 4px;
    border-radius: 12px;
    font-weight: bold;
    font-size: 18px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- FUNÇÕES ----------------
def formatar_jogo(jogo):
    return [f"{n:02d}" for n in sorted(jogo)]

def carregar_usuarios():
    with open(USERS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def salvar_usuarios(usuarios):
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(usuarios, f, indent=2)

def salvar_historico(usuario, registro):
    caminho = f"{HIST_DIR}/{usuario}.json"
    historico = []

    if os.path.exists(caminho):
        with open(caminho, "r", encoding="utf-8") as f:
            historico = json.load(f)

    historico.append(registro)

    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(historico, f, indent=2)

def carregar_historico(usuario):
    caminho = f"{HIST_DIR}/{usuario}.json"
    if os.path.exists(caminho):
        with open(caminho, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

# ---------------- SESSÃO ----------------
if "logado" not in st.session_state:
    st.session_state.logado = False

# ---------------- LOGIN ----------------
if not st.session_state.logado:
    st.title("🎰 NL LOTTO")
    st.subheader("Acesse sua conta")

    usuario = st.text_input("Usuário")
    senha = st.text_input("Senha", type="password")

    if st.button("Entrar / Criar conta"):
        usuarios = carregar_usuarios()

        if usuario in usuarios:
            if usuarios[usuario] == senha:
                st.session_state.logado = True
                st.session_state.usuario = usuario
                st.rerun()
            else:
                st.error("Senha incorreta")
        else:
            usuarios[usuario] = senha
            salvar_usuarios(usuarios)
            st.session_state.logado = True
            st.session_state.usuario = usuario
            st.rerun()

    st.stop()

# ---------------- DASHBOARD ----------------
st.sidebar.success(f"👤 {st.session_state.usuario}")

if st.sidebar.button("🚪 Sair"):
    st.session_state.logado = False
    st.rerun()

st.title("🎰 NL LOTTO")
st.caption("Inteligência estatística para geração de jogos")

loteria = st.sidebar.selectbox(
    "Escolha a loteria",
    ["Lotofácil", "Mega-Sena", "Quina"]
)

qtd = st.sidebar.slider("Quantidade de jogos", 1, 10, 1)

# ---------------- GERAR JOGOS ----------------
if st.sidebar.button("🎯 Gerar jogos"):
    jogos_gerados = []

    for _ in range(qtd):
        if loteria == "Lotofácil":
            dados = carregar_dados_lotofacil(DADOS_LOTOFACIL)
            jogo = gerar_lotofacil_inteligente(dados)

        elif loteria == "Mega-Sena":
            dados = carregar_dados_mega(DADOS_MEGA)
            jogo = gerar_mega_inteligente(dados)

        else:
            dados = carregar_dados_quina(DADOS_QUINA)
            jogo = gerar_quina_inteligente(dados)

        jogos_gerados.append(jogo)

    registro = {
        "data": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "loteria": loteria,
        "jogos": jogos_gerados
    }

    salvar_historico(st.session_state.usuario, registro)

    st.subheader("🎟️ Jogos Gerados")

    for i, jogo in enumerate(jogos_gerados, 1):
        jogo_formatado = formatar_jogo(jogo)
        st.markdown(f"**Jogo {i}**", unsafe_allow_html=True)
        st.markdown(
            " ".join([f"<span class='bola'>{n}</span>" for n in jogo_formatado]),
            unsafe_allow_html=True
        )

# ---------------- HISTÓRICO ----------------
st.divider()
st.subheader("📜 Histórico")

historico = carregar_historico(st.session_state.usuario)

if historico:
    for h in reversed(historico[-10:]):
        st.write(f"🕒 {h['data']} — {h['loteria']}")
        for jogo in h["jogos"]:
            jogo_formatado = formatar_jogo(jogo)
            st.markdown(
                " ".join([f"<span class='bola'>{n}</span>" for n in jogo_formatado]),
                unsafe_allow_html=True
            )
        st.divider()
else:
    st.info("Nenhum jogo salvo ainda.")
