# PROMPT 4: IMPLEMENTAR DASHBOARD STREAMLIT

## CONTEXTO

Você está **finalizando** o sistema **LogiNexo - Monitor de Inventário**.

**Progresso até agora:**
✅ Coletores funcionando (34 registros)
✅ Processamento operacional (19 indicadores + 18 benchmarks)
✅ Banco de dados populado com dados reais e processados

Agora vamos criar o **Dashboard Streamlit** - interface visual para acessar e visualizar todos os dados!

**Workspace:** `/home/casa/inteligencia_estoque`

---

## OBJETIVO

Criar um dashboard web interativo com:
1. **Página Inicial** - Overview do sistema
2. **Dados Brutos** - Visualizar dados coletados
3. **Indicadores** - Ver KPIs calculados
4. **Benchmarks** - Comparações setoriais
5. **Visualizações** - Gráficos interativos

---

## TAREFA 1: IMPLEMENTAR APP.PY PRINCIPAL

**Arquivo:** `src/dashboard/app.py`

```python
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
```

---

## TAREFA 2: PÁGINA DE DADOS BRUTOS

**Arquivo:** `src/dashboard/pages/1_📊_Dados_Brutos.py`

```python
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
```

---

## TAREFA 3: PÁGINA DE INDICADORES

**Arquivo:** `src/dashboard/pages/2_📈_Indicadores.py`

```python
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
```

---

## TAREFA 4: PÁGINA DE BENCHMARKS

**Arquivo:** `src/dashboard/pages/3_🎯_Benchmarks.py`

```python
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
```

---

## INSTRUÇÕES DE EXECUÇÃO

**Modo:** Agent-Assisted

**Sequência:**

1. ✅ Criar `src/dashboard/app.py`
2. ✅ Criar `src/dashboard/pages/1_📊_Dados_Brutos.py`
3. ✅ Criar `src/dashboard/pages/2_📈_Indicadores.py`
4. ✅ Criar `src/dashboard/pages/3_🎯_Benchmarks.py`
5. ✅ Criar `src/dashboard/__init__.py` (vazio)
6. ✅ Verificar criação

**Após implementar, executar:**

```bash
streamlit run src/dashboard/app.py
```

**Isso vai:**
- Abrir navegador automaticamente
- Mostrar dashboard em http://localhost:8501
- Permitir navegação entre páginas

**Me mostre:**
- Confirmação de que arquivos foram criados
- URL que abriu no navegador
- Screenshot ou descrição do dashboard

---

**MODO:** Agent-Assisted  
**LINGUAGEM:** Português BR

**PODE COMEÇAR! ESTA É A ÚLTIMA ETAPA!** 🎉🚀
