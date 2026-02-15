"""
Página: Dados Brutos Coletados
"""

import streamlit as st
import pandas as pd
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent))

from src.database.models import get_session, DadoBruto, FonteDados

st.set_page_config(page_title="Dados Brutos - LogiNexo", page_icon="📊", layout="wide")

st.title("📊 Dados Brutos Coletados")

# Buscar dados
session = get_session()

# Filtros
col1, col2, col3 = st.columns(3)

with col1:
    fontes = session.query(FonteDados).all()
    fonte_names = ["Todas"] + [f.nome for f in fontes]
    fonte_filter = st.selectbox("Fonte de Dados", fonte_names)

with col2:
    setores = session.query(DadoBruto.setor).distinct().all()
    setor_names = ["Todos"] + [s[0] for s in setores if s[0]]
    setor_filter = st.selectbox("Setor", setor_names)

with col3:
    tipo_dados = session.query(DadoBruto.tipo_dado).distinct().all()
    tipo_names = ["Todos"] + [t[0] for t in tipo_dados if t[0]]
    tipo_filter = st.selectbox("Tipo de Dado", tipo_names)

# Query com filtros
query = session.query(DadoBruto)

if fonte_filter != "Todas":
    fonte_id = next(f.id for f in fontes if f.nome == fonte_filter)
    query = query.filter(DadoBruto.fonte_id == fonte_id)

if setor_filter != "Todos":
    query = query.filter(DadoBruto.setor == setor_filter)

if tipo_filter != "Todos":
    query = query.filter(DadoBruto.tipo_dado == tipo_filter)

dados = query.all()

# Mostrar métricas
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total de Registros", len(dados))

with col2:
    fontes_unicas = len(set(d.fonte_id for d in dados))
    st.metric("Fontes Únicas", fontes_unicas)

with col3:
    setores_unicos = len(set(d.setor for d in dados if d.setor))
    st.metric("Setores", setores_unicos)

with col4:
    if dados:
        data_mais_recente = max(d.data_coleta for d in dados)
        st.metric("Última Coleta", data_mais_recente.strftime("%d/%m/%Y"))

# Tabela de dados
st.markdown("---")
st.markdown("### 📋 Tabela de Dados")

if dados:
    # Converter para DataFrame
    df = pd.DataFrame([{
        'ID': d.id,
        'Data Ref': d.data_referencia.strftime("%m/%Y") if d.data_referencia else "-",
        'Tipo': d.tipo_dado,
        'Setor': d.setor,
        'Região': d.regiao,
        'Valor': f"{d.valor_numerico:,.2f}" if d.valor_numerico else "-",
        'Unidade': d.unidade,
        'Status': d.status
    } for d in dados])
    
    st.dataframe(df, use_container_width=True, height=400)
    
    # Botão de download
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Baixar CSV",
        data=csv,
        file_name="loginexo_dados_brutos.csv",
        mime="text/csv"
    )
else:
    st.info("Nenhum dado encontrado com os filtros selecionados.")

session.close()
