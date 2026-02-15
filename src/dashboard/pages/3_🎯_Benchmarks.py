"""
Página: Benchmarks Setoriais
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent))

from src.database.models import get_session, Benchmark

st.set_page_config(page_title="Benchmarks - LogiNexo", page_icon="🎯", layout="wide")

st.title("🎯 Benchmarks Setoriais")

session = get_session()

benchmarks = session.query(Benchmark).all()

if not benchmarks:
    st.warning("Nenhum benchmark encontrado. Execute o processamento primeiro.")
    st.stop()

# Converter para DataFrame
df = pd.DataFrame([{
    'Setor': b.setor,
    'Período': f"{b.periodo_inicio.strftime('%m/%Y')} - {b.periodo_fim.strftime('%m/%Y')}",
    'Giro Médio': b.giro_media,
    'Giro Mediana': b.giro_mediana,
    'Giro P75': b.giro_percentil_75,
    'Giro P90': b.giro_percentil_90,
    'Tendência': b.tendencia_giro,
    'Variação (%)': b.variacao_trimestral_giro,
    'Confiança': f"{b.confidence_score:.0%}" if b.confidence_score else "N/A",
    'Empresas': b.numero_empresas
} for b in benchmarks])

# Métricas
st.markdown("### 📊 Resumo")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Setores Analisados", df['Setor'].nunique())

with col2:
    st.metric("Total de Benchmarks", len(df))

with col3:
    tendencia_alta = (df['Tendência'] == 'Alta').sum()
    st.metric("Tendências de Alta", tendencia_alta)

with col4:
    tendencia_queda = (df['Tendência'] == 'Queda').sum()
    st.metric("Tendências de Queda", tendencia_queda, delta=f"-{tendencia_queda}")

# Gráfico de giro médio por setor
st.markdown("---")
st.markdown("### 📊 Giro Médio por Setor")

df_plot = df.dropna(subset=['Giro Médio']).groupby('Setor')['Giro Médio'].mean().reset_index()

if not df_plot.empty:
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=df_plot['Setor'],
        y=df_plot['Giro Médio'],
        marker_color='#1f77b4',
        text=df_plot['Giro Médio'].round(2),
        textposition='auto'
    ))
    
    fig.update_layout(
        title='Giro de Estoque Médio por Setor',
        xaxis_title='Setor',
        yaxis_title='Giro (vezes)',
        height=400
    )
    
    st.plotly_chart(fig, use_container_width=True)

# Análise de tendências
st.markdown("---")
st.markdown("### 📈 Análise de Tendências")

col1, col2 = st.columns(2)

with col1:
    df_tendencia = df['Tendência'].value_counts().reset_index()
    df_tendencia.columns = ['Tendência', 'Quantidade']
    
    fig = go.Figure(data=[go.Pie(
        labels=df_tendencia['Tendência'],
        values=df_tendencia['Quantidade'],
        hole=0.3
    )])
    
    fig.update_layout(title='Distribuição de Tendências')
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("#### 🎯 Insights")
    
    for _, row in df_tendencia.iterrows():
        tendencia = row['Tendência']
        qtd = row['Quantidade']
        
        if tendencia == 'Alta':
            st.success(f"✅ {qtd} setor(es) em tendência de ALTA")
        elif tendencia == 'Queda':
            st.error(f"⚠️ {qtd} setor(es) em tendência de QUEDA")
        else:
            st.info(f"➡️ {qtd} setor(es) ESTÁVEL")

# Tabela completa
st.markdown("---")
st.markdown("### 📋 Tabela Completa de Benchmarks")
st.dataframe(df, use_container_width=True, height=300)

# Download
csv = df.to_csv(index=False).encode('utf-8')
st.download_button(
    label="📥 Baixar Benchmarks (CSV)",
    data=csv,
    file_name="loginexo_benchmarks.csv",
    mime="text/csv"
)

session.close()
