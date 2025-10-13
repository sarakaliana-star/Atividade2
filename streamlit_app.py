import streamlit as st

# 1. Título do seu aplicativo
st.title("🔗 Projeto com Link Externo")

# 2. Escreve uma mensagem
st.write("Acesse o seu outro projeto através do link abaixo:")
st.write("---")

# 3. O SEU LINK no formato de botão
url_do_seu_outro_projeto = "https://legendary-journey-g4w679pp6rw72pvjj-8501.app.github.dev/"

st.link_button("Ir para a Jornada Lendária", url_do_seu_outro_projeto)
