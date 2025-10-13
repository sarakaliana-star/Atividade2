import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

st.title("📊 Escolas do MEPES e Escolas Rurais - Censo Escolar 2024")

# ---------------------------
# Carregar planilha
# ---------------------------
df = pd.read_excel("tx_rend_escolas_2024.xlsx")

# ---------------------------
# Selecionar apenas colunas importantes
# ---------------------------
df = df[['Nome do Município', 'Nome da Escola', 'Dependência Administrativa', 
         'Taxa de Aprovação', 'Taxa de Reprovação', 'Taxa de Abandono']]

# Renomear colunas para ficar mais amigável
df = df.rename(columns={
    'Nome do Município': 'Município',
    'Dependência Administrativa': 'Localização'
})

# ---------------------------
# Limpeza da coluna Localização
# ---------------------------
df['Localização'] = df['Localização'].astype(str).str.strip().str.capitalize()

# Converter taxas para numérico
df['Taxa de Aprovação'] = pd.to_numeric(df['Taxa de Aprovação'], errors='coerce')

# Filtrar apenas Estadual e Privada
tipos_validos = ['Estadual', 'Privada']
df_comparacao = df[df['Localização'].isin(tipos_validos)]

# Agrupar e calcular média
taxa_media = df_comparacao.groupby('Localização')['Taxa de Aprovação'].mean().reset_index()

st.subheader("📊 Comparação da Taxa de Aprovação: Estadual x Privada")
st.bar_chart(taxa_media.set_index('Localização'))

# ---------------------------
# Tabela detalhada: Município + Escola + taxas
# ---------------------------
st.subheader("🗂️ Escolas com Municípios e Taxas")
df_tabela = df[['Município', 'Nome da Escola', 'Localização',
                'Taxa de Aprovação', 'Taxa de Reprovação', 'Taxa de Abandono']]
st.dataframe(df_tabela)

# ---------------------------
# Comparação da taxa de aprovação: Estadual vs Privada
# ---------------------------
st.subheader("📊 Comparação da Taxa de Aprovação: Estadual x Privada")
tipos_validos = ['Estadual', 'Privada']
df_comparacao = df[df['Localização'].isin(tipos_validos)]
taxa_media = df_comparacao.groupby('Localização')['Taxa de Aprovação'].mean().reset_index()
st.bar_chart(taxa_media.set_index('Localização'))

# ---------------------------
# Tabela opcional: taxa de aprovação por escola
# ---------------------------
st.subheader("📈 Taxa de Aprovação por Escola")
st.dataframe(df[['Município', 'Nome da Escola', 'Localização', 'Taxa de Aprovação']])
