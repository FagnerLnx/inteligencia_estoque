"""
LogiNexo Dashboard - Aplicação Streamlit Principal
"""

import streamlit as st
import sys
from pathlib import Path

# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.utils.logger import logger

# Configuração da página
st.set_page_config(
    page_title="LogiNexo - Monitor de Inventário",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS customizado
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 0.3rem;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">📊 LogiNexo - Monitor de Inventário</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Conectando Dados a Decisões Logísticas</div>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://via.placeholder.com/200x80/1f77b4/ffffff?text=LogiNexo", use_container_width=True)
    st.markdown("---")
    
    st.markdown("### 🎯 Navegação")
    st.markdown("""
    **Páginas Disponíveis:**
    - 🏠 Home (esta página)
    - 📊 Dados Brutos
    - 📈 Indicadores
    - 🎯 Benchmarks
    - 📉 Visualizações
    """)
    
    st.markdown("---")
    st.markdown("### ℹ️ Sobre")
    st.markdown("""
    **LogiNexo** transforma dados públicos em inteligência de mercado 
    sobre gestão de inventário.
    
    **Versão:** 1.0.0  
    **Desenvolvido por:** Fagner Peçanha
    """)

# Conteúdo principal
st.markdown("## 🎯 Bem-vindo ao LogiNexo!")

st.markdown("""
Este sistema coleta, processa e analisa dados de **gestão de inventário** 
de fontes públicas (IBGE, B3, FGV, CNI) para gerar insights acionáveis.
""")

# Métricas principais
from src.database.models import get_session, DadoBruto, Indicador, Benchmark

session = get_session()

col1, col2, col3, col4 = st.columns(4)

with col1:
    count_dados = session.query(DadoBruto).count()
    st.metric("📊 Dados Coletados", count_dados)

with col2:
    count_indicadores = session.query(Indicador).count()
    st.metric("📈 Indicadores", count_indicadores)

with col3:
    count_benchmarks = session.query(Benchmark).count()
    st.metric("🎯 Benchmarks", count_benchmarks)

with col4:
    st.metric("✅ Status", "Operacional", delta="100%")

session.close()

# Seções informativas
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🔄 Fluxo de Dados")
    st.markdown("""
    1. **Coleta** - APIs públicas e scrapers
    2. **Limpeza** - Remoção de duplicatas e outliers
    3. **Processamento** - Cálculo de KPIs
    4. **Benchmarking** - Comparações setoriais
    5. **Visualização** - Dashboards e relatórios
    """)

with col2:
    st.markdown("### 📊 Indicadores Disponíveis")
    st.markdown("""
    - **Giro de Estoque** - Rotatividade do inventário
    - **Cobertura** - Dias de estoque disponível
    - **Acuracidade** - Precisão do inventário
    - **Perdas** - Taxa de perdas por setor
    - **Tendências** - Análise temporal
    """)

# Quick Actions
st.markdown("---")
st.markdown("### ⚡ Ações Rápidas")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📊 Ver Dados Brutos", use_container_width=True):
        st.info("👈 Use o menu lateral para navegar para 'Dados Brutos'")

with col2:
    if st.button("📈 Ver Indicadores", use_container_width=True):
        st.info("👈 Use o menu lateral para navegar para 'Indicadores'")

with col3:
    if st.button("🎯 Ver Benchmarks", use_container_width=True):
        st.info("👈 Use o menu lateral para navegar para 'Benchmarks'")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 0.9rem;'>
    LogiNexo v1.0.0 | Desenvolvido com ❤️ por Fagner Peçanha | 
    Dados atualizados em tempo real
</div>
""", unsafe_allow_html=True)
