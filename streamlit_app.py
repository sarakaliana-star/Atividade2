import streamlit as st

# O link que leva ao seu projeto do Codespaces
url_do_seu_projeto_mepes = "https://legendary-journey-g4w679pp6rw72pvjj.github.dev/"

st.set_page_config(layout="wide") 

st.title("Atividade 2: Acesso ao Projeto Principal")
st.markdown("---") 

st.markdown(
    """
    Esta é a página principal da sua Atividade 2. 

    Use o botão abaixo para acessar o **Projeto de Escolas do MEPES e Rurais**, onde você está desenvolvendo sua análise:
    """
)

# O botão que criará o link de acesso direto
st.link_button(
    "Acessar Projeto MEPES e Rurais", 
    url_do_seu_projeto_mepes
)
