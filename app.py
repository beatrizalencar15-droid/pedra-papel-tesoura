# pedra-papel-tesoura
# Jogo de Pedra, Papel e Tesoura desenvolvido com Python e Streamlit

import streamlit as st
import random

st.set_page_config(page_title="Pedra, Papel e Tesoura")

st.title("✊ Pedra, Papel e Tesoura ✂️")

st.write("Escolha sua jogada e desafie o computador!")

jogador = st.selectbox(
    "Qual será sua escolha?",
    ["Pedra", "Papel", "Tesoura"]
)

if st.button("JOGAR"):

    computador = random.choice(
        ["Pedra", "Papel", "Tesoura"]
    )

    st.write("Sua escolha:", jogador)
    st.write("Escolha do computador:", computador)

    if jogador == computador:
        st.warning("Empate!")

    elif (
        (jogador == "Pedra" and computador == "Tesoura")
        or (jogador == "Papel" and computador == "Pedra")
        or (jogador == "Tesoura" and computador == "Papel")
    ):
        st.success("Parabéns! Você venceu!")

    else:
        st.error("O computador venceu!")

st.caption("Jogo desenvolvido com Python e Streamlit.")
