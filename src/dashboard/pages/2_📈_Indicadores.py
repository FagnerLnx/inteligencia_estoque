"""
Página: Indicadores Calculados
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent))

from src.database.models import get_session, Indicador

st.set_page_config(page_title="Indicadores - LogiNexo", page_icon="📈", layout="wide")

st.title("📈 Indicadores de Inventário")

session = get_session()

# Filtro por setor
setores = session.query(Indicador.setor).distinct().all()
setor_names = ["Todos"] + [s[0] for s in setores if s[0]]
setor_filter = st.selectbox("Filtrar por Setor", setor_names)

# Query
query = session.query(Indicador)
if setor_filter != "Todos":
    query = query.filter(Indicador.setor == setor_filter)

indicadores = query.all()

if not indicadores:
    st.warning("Nenhum indicador encontrado. Execute o processamento primeiro.")
    st.stop()

# Converter para DataFrame
df = pd.DataFrame([{
    'Setor': i.setor,
    'Data': i.data_referencia.strftime("%m/%Y") if i.data_referencia else "-",
    'Giro': i.giro_estoque,
    'Cobertura (dias)': i.cobertura_dias,
    'Acuracidade (%)': i.acuracidade_media,
    'Perdas (%)': i.taxa_perdas_total,
    'Confiabilidade': i.confiabilidade,
    'Amostra': i.numero_empresas_amostra
} for i in indicadores])

# Métricas principais (médias)
st.markdown("### 📊 Visão Geral")

col1, col2, col3, col4 = st.columns(4)

with col1:
    giro_medio = df['Giro'].dropna().mean()
    st.metric("Giro Médio", f"{giro_medio:.1f}x" if giro_medio else "N/A")

with col2:
    cobertura_media = df['Cobertura (dias)'].dropna().mean()
    st.metric("Cobertura Média", f"{cobertura_media:.0f} dias" if cobertura_media else "N/A")

with col3:
    acuracidade_media = df['Acuracidade (%)'].dropna().mean()
    st.metric("Acuracidade Média", f"{acuracidade_media:.1f}%" if acuracidade_media else "N/A")

with col4:
    perdas_media = df['Perdas (%)'].dropna().mean()
    st.metric("Perdas Médias", f"{perdas_media:.1f}%" if perdas_media else "N/A")

# Gráficos
st.markdown("---")
st.markdown("### 📊 Visualizações")

tab1, tab2, tab3 = st.tabs(["Giro de Estoque", "Acuracidade", "Perdas"])

with tab1:
    df_giro = df.dropna(subset=['Giro'])
    if not df_giro.empty:
        fig = px.bar(
            df_giro, 
            x='Setor', 
            y='Giro',
            title='Giro de Estoque por Setor',
            color='Giro',
            color_continuous_scale='Blues'
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Sem dados de giro disponíveis")

with tab2:
    df_acuracidade = df.dropna(subset=['Acuracidade (%)'])
    if not df_acuracidade.empty:
        fig = px.bar(
            df_acuracidade,
            x='Setor',
            y='Acuracidade (%)',
            title='Acuracidade de Inventário por Setor',
            color='Acuracidade (%)',
            color_continuous_scale='Greens'
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Sem dados de acuracidade disponíveis")

with tab3:
    df_perdas = df.dropna(subset=['Perdas (%)'])
    if not df_perdas.empty:
        fig = px.bar(
            df_perdas,
            x='Setor',
            y='Perdas (%)',
            title='Taxa de Perdas por Setor',
            color='Perdas (%)',
            color_continuous_scale='Reds'
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Sem dados de perdas disponíveis")

# Tabela detalhada
st.markdown("---")
st.markdown("### 📋 Tabela Detalhada")
st.dataframe(df, use_container_width=True, height=300)

# Download
csv = df.to_csv(index=False).encode('utf-8')
st.download_button(
    label="📥 Baixar Indicadores (CSV)",
    data=csv,
    file_name="loginexo_indicadores.csv",
    mime="text/csv"
)

session.close()
