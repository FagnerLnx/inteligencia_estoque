# SPECS - LogiNexo: Monitor de Inventário
## Technical Specifications Document

---

**Versão:** 1.0  
**Data:** Fevereiro 2026  
**Arquiteto:** MAX (Agente de Projetos)  
**Product Owner:** Fagner Peçanha de Oliveira

---

## ÍNDICE

1. [Visão Geral Técnica](#1-visão-geral-técnica)
2. [Arquitetura do Sistema](#2-arquitetura-do-sistema)
3. [Stack Tecnológica](#3-stack-tecnológica)
4. [Estrutura de Dados](#4-estrutura-de-dados)
5. [Módulos e Componentes](#5-módulos-e-componentes)
6. [Pipelines de Dados](#6-pipelines-de-dados)
7. [Geração de Relatórios](#7-geração-de-relatórios)
8. [Automação e Agendamento](#8-automação-e-agendamento)
9. [Segurança e Compliance](#9-segurança-e-compliance)
10. [Deploy e Infraestrutura](#10-deploy-e-infraestrutura)
11. [Roadmap Técnico](#11-roadmap-técnico)
12. [Anexos](#12-anexos)

---

## 1. VISÃO GERAL TÉCNICA

### 1.1 Princípios de Design

**Automação First**
- Máximo de processos automatizados
- Intervenção manual apenas em análise/escrita final
- Objetivo: produzir relatório em < 8h de trabalho

**Python-Centric**
- Linguagem principal: Python 3.10+
- Ecossistema maduro para data science
- Bibliotecas consolidadas (pandas, reportlab, etc)

**Modular e Escalável**
- Cada módulo funciona independentemente
- Fácil adicionar novos setores/indicadores
- Preparado para expandir para Opções A, B, C

**Simples de Operar**
- Interface via Streamlit (web-based, sem necessidade de IDE)
- Scripts CLI com comandos claros
- Logs detalhados para troubleshooting

**Data-Driven**
- Todas decisões baseadas em dados coletados
- Versionamento de datasets (rastreabilidade)
- Qualidade de dados > quantidade de dados

### 1.2 Premissas Técnicas

✅ Operador tem acesso a internet estável  
✅ Máquina local: Linux Mint / 8GB RAM / 50GB disco  
✅ Sem necessidade de servidor cloud (Fase 1)  
✅ Dados públicos acessíveis via APIs/scraping  
✅ Relatórios gerados localmente, enviados manualmente  

### 1.3 Restrições

❌ Sem acesso a dados proprietários de empresas (Fase 1)  
❌ Sem banco de dados corporativo (usar SQLite local)  
❌ Sem equipe técnica (solução must be single-user)  
❌ Budget zero para infraestrutura (cloud-free MVP)  

---

## 2. ARQUITETURA DO SISTEMA

### 2.1 Diagrama de Arquitetura Macro

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                          LOGINEXO - ARQUITETURA                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                        CAMADA DE COLETA                              │  │
│  ├──────────────────────────────────────────────────────────────────────┤  │
│  │                                                                      │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌────────────┐    │  │
│  │  │ IBGE/SIDRA │  │ FGV/IBRE   │  │ B3 (RI)    │  │ Scrapers   │    │  │
│  │  │  API       │  │  API       │  │  Scraper   │  │ Customiz.  │    │  │
│  │  └─────┬──────┘  └─────┬──────┘  └─────┬──────┘  └─────┬──────┘    │  │
│  │        │                │                │                │          │  │
│  │        └────────────────┴────────────────┴────────────────┘          │  │
│  │                                │                                     │  │
│  └────────────────────────────────┼─────────────────────────────────────┘  │
│                                   │                                        │
│                                   ▼                                        │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                    CAMADA DE PROCESSAMENTO                           │  │
│  ├──────────────────────────────────────────────────────────────────────┤  │
│  │                                                                      │  │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │  │
│  │  │  Limpeza e   │  │  Cálculo de  │  │ Agregação e  │              │  │
│  │  │ Padronização │→ │  Indicadores │→ │  Benchmark   │              │  │
│  │  └──────────────┘  └──────────────┘  └──────┬───────┘              │  │
│  │                                             │                        │  │
│  └─────────────────────────────────────────────┼────────────────────────┘  │
│                                                │                           │
│                                                ▼                           │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                    CAMADA DE PERSISTÊNCIA                            │  │
│  ├──────────────────────────────────────────────────────────────────────┤  │
│  │                                                                      │  │
│  │                      ┌────────────────────┐                          │  │
│  │                      │   SQLite Database  │                          │  │
│  │                      │                    │                          │  │
│  │                      │ • dados_brutos     │                          │  │
│  │                      │ • indicadores      │                          │  │
│  │                      │ • benchmarks       │                          │  │
│  │                      │ • metadados        │                          │  │
│  │                      └─────────┬──────────┘                          │  │
│  │                                │                                     │  │
│  └────────────────────────────────┼─────────────────────────────────────┘  │
│                                   │                                        │
│                                   ▼                                        │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                     CAMADA DE APRESENTAÇÃO                           │  │
│  ├──────────────────────────────────────────────────────────────────────┤  │
│  │                                                                      │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌────────────┐    │  │
│  │  │ Dashboard  │  │ Gerador    │  │ Gerador    │  │ Exportador │    │  │
│  │  │ Streamlit  │  │ PDF        │  │ Gráficos   │  │ CSV/Excel  │    │  │
│  │  └────────────┘  └────────────┘  └────────────┘  └────────────┘    │  │
│  │                                                                      │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                     CAMADA DE ORQUESTRAÇÃO                           │  │
│  ├──────────────────────────────────────────────────────────────────────┤  │
│  │                                                                      │  │
│  │                 ┌─────────────────────────────┐                      │  │
│  │                 │   Scheduler (APScheduler)   │                      │  │
│  │                 │                             │                      │  │
│  │                 │ • Coleta mensal automática  │                      │  │
│  │                 │ • Processamento agendado    │                      │  │
│  │                 │ • Alertas e notificações    │                      │  │
│  │                 └─────────────────────────────┘                      │  │
│  │                                                                      │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Fluxo de Dados End-to-End

```
[FONTES PÚBLICAS] 
      ↓
[API Collectors + Scrapers] → coleta automática mensal
      ↓
[Raw Data Storage] → SQLite: tabela dados_brutos
      ↓
[Data Cleaning Pipeline] → normalização, deduplicação
      ↓
[Indicator Calculation] → giro, acuracidade, perdas
      ↓
[Benchmark Aggregation] → médias setoriais, percentis
      ↓
[Processed Data Storage] → SQLite: tabelas indicadores + benchmarks
      ↓
[Report Generator] → PDF com ReportLab + Jinja2 templates
      ↓
[Output] → relatório.pdf salvo em /outputs/[mes]-[ano]/
      ↓
[Manual Delivery] → Fagner envia por email aos clientes
```

### 2.3 Arquitetura de Pastas

```
loginexo/
│
├── README.md                          # Documentação principal
├── requirements.txt                   # Dependências Python
├── config.yaml                        # Configurações globais
├── .env.example                       # Template de variáveis de ambiente
│
├── src/                               # Código fonte
│   │
│   ├── collectors/                    # MÓDULO 1: Coleta de dados
│   │   ├── __init__.py
│   │   ├── base_collector.py          # Classe abstrata base
│   │   ├── ibge_collector.py          # Coleta IBGE/SIDRA
│   │   ├── fgv_collector.py           # Coleta FGV/IBRE
│   │   ├── b3_collector.py            # Scraper balanços B3
│   │   ├── custom_scrapers/           # Scrapers especializados
│   │   │   ├── ilos_scraper.py
│   │   │   ├── cni_scraper.py
│   │   │   └── antt_scraper.py
│   │   └── schemas/                   # Validação de dados brutos
│   │       └── raw_data_schema.py
│   │
│   ├── processors/                    # MÓDULO 2: Processamento
│   │   ├── __init__.py
│   │   ├── data_cleaner.py            # Limpeza e normalização
│   │   ├── indicator_calculator.py    # Cálculo de KPIs
│   │   ├── benchmark_engine.py        # Agregação de benchmarks
│   │   ├── trend_analyzer.py          # Análise de tendências
│   │   └── utils/
│   │       ├── outlier_detection.py
│   │       └── missing_data_handler.py
│   │
│   ├── generators/                    # MÓDULO 3: Geração de outputs
│   │   ├── __init__.py
│   │   ├── pdf_generator.py           # Geração de PDFs
│   │   ├── chart_generator.py         # Gráficos (matplotlib/plotly)
│   │   ├── insight_generator.py       # Geração de insights textuais
│   │   ├── templates/
│   │   │   ├── relatorio_base.html    # Template Jinja2
│   │   │   ├── secao_giro.html
│   │   │   ├── secao_acuracidade.html
│   │   │   └── secao_perdas.html
│   │   └── styles/
│   │       └── loginexo_theme.css
│   │
│   ├── database/                      # MÓDULO 4: Persistência
│   │   ├── __init__.py
│   │   ├── models.py                  # Modelos SQLAlchemy
│   │   ├── crud.py                    # Operações CRUD
│   │   ├── migrations/                # Versionamento de schema
│   │   │   └── alembic/
│   │   └── queries/                   # Queries SQL complexas
│   │       └── benchmark_queries.py
│   │
│   ├── dashboard/                     # MÓDULO 5: Interface Streamlit
│   │   ├── __init__.py
│   │   ├── app.py                     # Aplicação principal
│   │   ├── pages/
│   │   │   ├── 1_coleta.py            # Página de coleta manual
│   │   │   ├── 2_processamento.py     # Visualizar dados processados
│   │   │   ├── 3_relatorios.py        # Gerar relatórios
│   │   │   └── 4_configuracoes.py     # Settings
│   │   └── components/
│   │       ├── data_viewer.py
│   │       ├── chart_widgets.py
│   │       └── export_buttons.py
│   │
│   ├── orchestrator/                  # MÓDULO 6: Automação
│   │   ├── __init__.py
│   │   ├── scheduler.py               # APScheduler config
│   │   ├── job_definitions.py         # Definição de jobs
│   │   └── notifications.py           # Email/alertas
│   │
│   └── utils/                         # Utilitários globais
│       ├── __init__.py
│       ├── logger.py                  # Configuração de logs
│       ├── config_loader.py           # Leitura de config.yaml
│       ├── validators.py              # Validadores de dados
│       └── helpers.py                 # Funções auxiliares
│
├── data/                              # Armazenamento de dados
│   ├── raw/                           # Dados brutos coletados
│   │   ├── ibge/
│   │   ├── fgv/
│   │   └── b3/
│   ├── processed/                     # Dados processados
│   ├── cache/                         # Cache de requisições
│   └── database/
│       └── loginexo.db                # SQLite database
│
├── outputs/                           # Relatórios gerados
│   ├── 2026-01/
│   │   ├── LogiNexo_Jan2026_v1.pdf
│   │   └── graficos/
│   └── 2026-02/
│
├── tests/                             # Testes automatizados
│   ├── unit/
│   │   ├── test_collectors.py
│   │   ├── test_processors.py
│   │   └── test_generators.py
│   ├── integration/
│   │   └── test_full_pipeline.py
│   └── fixtures/
│       └── sample_data.json
│
├── scripts/                           # Scripts CLI
│   ├── setup_initial.py               # Configuração inicial
│   ├── collect_monthly.py             # Coleta mensal manual
│   ├── generate_report.py             # Geração de relatório
│   ├── backup_database.py             # Backup do SQLite
│   └── export_data.py                 # Exportar dados para Excel
│
├── docs/                              # Documentação
│   ├── PRD.md                         # Product Requirements (já existe)
│   ├── SPECS.md                       # Este documento
│   ├── API_DOCS.md                    # Documentação das fontes de dados
│   ├── USER_GUIDE.md                  # Guia do usuário (Fagner)
│   └── TROUBLESHOOTING.md             # Solução de problemas
│
└── logs/                              # Arquivos de log
    ├── collectors.log
    ├── processors.log
    └── errors.log
```

---

## 3. STACK TECNOLÓGICA

### 3.1 Linguagem e Versão

**Python 3.10+**
- Escolha justificada: ecossistema maduro para data science
- Type hints nativos (melhor manutenibilidade)
- Suporte a structural pattern matching
- Compatibilidade com todas bibliotecas necessárias

### 3.2 Bibliotecas Core

#### **Coleta de Dados**
```python
requests==2.31.0          # HTTP requests
beautifulsoup4==4.12.0    # HTML parsing
lxml==5.1.0               # XML/HTML parser (mais rápido)
selenium==4.16.0          # Para sites com JavaScript
sidrapy==0.1.9            # API IBGE/SIDRA
pandas==2.1.4             # Manipulação de dados
openpyxl==3.1.2           # Ler/escrever Excel
```

#### **Processamento de Dados**
```python
pandas==2.1.4             # DataFrames
numpy==1.26.2             # Operações numéricas
scipy==1.11.4             # Estatística avançada
scikit-learn==1.3.2       # Outlier detection, clustering
```

#### **Persistência**
```python
sqlalchemy==2.0.23        # ORM
alembic==1.13.0           # Migrations de banco
sqlite3                   # Built-in Python (sem install)
```

#### **Geração de Relatórios**
```python
reportlab==4.0.7          # Geração de PDFs
matplotlib==3.8.2         # Gráficos estáticos
plotly==5.18.0            # Gráficos interativos (para dashboard)
jinja2==3.1.2             # Templates HTML
weasyprint==60.1          # HTML → PDF (alternativa)
```

#### **Dashboard**
```python
streamlit==1.29.0         # Interface web
streamlit-aggrid==0.3.4   # Tabelas interativas
plotly==5.18.0            # Gráficos no dashboard
```

#### **Automação e Agendamento**
```python
apscheduler==3.10.4       # Scheduler de jobs
python-dotenv==1.0.0      # Gerenciamento de variáveis ambiente
pyyaml==6.0.1             # Leitura de config.yaml
```

#### **Utilitários**
```python
loguru==0.7.2             # Logging avançado
tqdm==4.66.1              # Progress bars
python-dateutil==2.8.2    # Manipulação de datas
retry==0.9.2              # Retry decorators
```

#### **Qualidade de Código**
```python
pytest==7.4.3             # Testes
black==23.12.0            # Code formatter
flake8==6.1.0             # Linter
mypy==1.7.1               # Type checker
```

### 3.3 Ferramentas de Desenvolvimento

**IDE/Editor:** Google Antigravity (configurado)  
**Controle de Versão:** Git (local) + GitHub (backup)  
**Ambiente Virtual:** venv (já criado)  
**Package Manager:** pip  

### 3.4 Infraestrutura (Fase 1 - Local)

**Computador:** Linux Mint Xfce  
**Banco de Dados:** SQLite 3.37+  
**Servidor Web:** Streamlit built-in (local only)  
**Email:** SMTP via Gmail (para envio de relatórios)  

### 3.5 Roadmap de Infraestrutura (Fases Futuras)

**Fase 2 (Meses 4-6):**
- Migrar SQLite → PostgreSQL (se > 15 clientes)
- Deploy do dashboard: Streamlit Cloud (free tier)
- Backup automático: Google Drive API

**Fase 3 (Meses 7-12):**
- Migrar scrapers para cloud (AWS Lambda / GCP Functions)
- Armazenamento: AWS S3 ou Google Cloud Storage
- Banco: Supabase ou Railway (PostgreSQL gerenciado)

---

## 4. ESTRUTURA DE DADOS

### 4.1 Modelo de Dados Relacional (SQLite)

```sql
-- ============================================================================
-- TABELA: fontes_dados
-- Catálogo de todas as fontes de dados utilizadas
-- ============================================================================
CREATE TABLE fontes_dados (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(100) NOT NULL,              -- Ex: "IBGE/SIDRA"
    tipo VARCHAR(50) NOT NULL,                -- "API", "Scraper", "Manual"
    url_base TEXT,                            -- URL principal
    frequencia_atualizacao VARCHAR(20),       -- "Mensal", "Trimestral"
    ultima_coleta TIMESTAMP,
    ativo BOOLEAN DEFAULT 1,
    metadados JSON,                           -- Configurações específicas
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================================
-- TABELA: dados_brutos
-- Armazena todos os dados coletados antes do processamento
-- ============================================================================
CREATE TABLE dados_brutos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fonte_id INTEGER NOT NULL,
    data_referencia DATE NOT NULL,            -- Mês/ano dos dados
    tipo_dado VARCHAR(100),                   -- "Giro", "Acuracidade", etc
    setor VARCHAR(50),                        -- "Automotivo", "Consumo"
    regiao VARCHAR(50),                       -- "ABC", "Grande SP", "Nacional"
    valor_numerico REAL,
    valor_texto TEXT,
    unidade VARCHAR(20),                      -- "%", "dias", "R$"
    payload_completo JSON,                    -- Dados raw completos
    hash_validacao VARCHAR(64),               -- MD5 para detectar duplicatas
    status VARCHAR(20) DEFAULT 'coletado',    -- "coletado", "processado"
    data_coleta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (fonte_id) REFERENCES fontes_dados(id)
);

-- Índices para performance
CREATE INDEX idx_dados_brutos_data_ref ON dados_brutos(data_referencia);
CREATE INDEX idx_dados_brutos_setor ON dados_brutos(setor);
CREATE INDEX idx_dados_brutos_tipo ON dados_brutos(tipo_dado);
CREATE UNIQUE INDEX idx_dados_brutos_hash ON dados_brutos(hash_validacao);

-- ============================================================================
-- TABELA: indicadores
-- KPIs calculados a partir dos dados brutos
-- ============================================================================
CREATE TABLE indicadores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data_referencia DATE NOT NULL,
    setor VARCHAR(50) NOT NULL,
    regiao VARCHAR(50),
    porte_empresa VARCHAR(20),                -- "Pequeno", "Médio", "Grande"
    
    -- Indicadores de Giro de Estoque
    giro_estoque REAL,                        -- Número de vezes
    cobertura_dias REAL,                      -- Dias de cobertura
    
    -- Indicadores de Acuracidade
    acuracidade_media REAL,                   -- Percentual (0-100)
    percentil_acuracidade_95 REAL,
    percentil_acuracidade_98 REAL,
    percentil_acuracidade_99 REAL,
    
    -- Indicadores de Perdas
    taxa_perdas_total REAL,                   -- Percentual do estoque
    perdas_obsolescencia REAL,
    perdas_vencimento REAL,
    perdas_dano REAL,
    perdas_roubo REAL,
    
    -- Indicadores Complementares
    investimento_wms REAL,                    -- R$ médio investido
    adocao_rfid REAL,                         -- Percentual de empresas
    tempo_inventario_ciclico REAL,            -- Horas médias
    
    -- Metadados
    numero_empresas_amostra INTEGER,          -- Tamanho da amostra
    fonte_calculo TEXT,                       -- Descrição da metodologia
    confiabilidade VARCHAR(20),               -- "Alta", "Média", "Baixa"
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Índices
CREATE INDEX idx_indicadores_data_setor ON indicadores(data_referencia, setor);
CREATE INDEX idx_indicadores_regiao ON indicadores(regiao);

-- ============================================================================
-- TABELA: benchmarks
-- Comparações e médias setoriais agregadas
-- ============================================================================
CREATE TABLE benchmarks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    periodo_inicio DATE NOT NULL,
    periodo_fim DATE NOT NULL,
    setor VARCHAR(50) NOT NULL,
    regiao VARCHAR(50),
    
    -- Estatísticas de Giro
    giro_media REAL,
    giro_mediana REAL,
    giro_percentil_25 REAL,
    giro_percentil_75 REAL,
    giro_percentil_90 REAL,
    giro_desvio_padrao REAL,
    
    -- Estatísticas de Acuracidade
    acuracidade_media REAL,
    acuracidade_mediana REAL,
    acuracidade_percentil_75 REAL,
    acuracidade_percentil_90 REAL,
    
    -- Estatísticas de Perdas
    perdas_media REAL,
    perdas_mediana REAL,
    perdas_percentil_75 REAL,
    
    -- Tendências
    tendencia_giro VARCHAR(20),               -- "Alta", "Estável", "Queda"
    variacao_trimestral_giro REAL,            -- Percentual
    variacao_anual_giro REAL,
    
    numero_empresas INTEGER,
    confidence_score REAL,                    -- 0-1 (confiabilidade)
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================================
-- TABELA: relatorios_gerados
-- Histórico de relatórios produzidos
-- ============================================================================
CREATE TABLE relatorios_gerados (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mes_referencia DATE NOT NULL,             -- Ex: "2026-01-01"
    versao INTEGER DEFAULT 1,
    tipo VARCHAR(50) DEFAULT 'mensal',        -- "mensal", "customizado"
    filepath TEXT NOT NULL,                   -- Caminho do PDF gerado
    
    -- Conteúdo do Relatório
    secoes_incluidas JSON,                    -- ["giro", "acuracidade", ...]
    insights_principais TEXT,                 -- Bullets do resumo executivo
    recomendacao_principal TEXT,
    
    -- Métricas de Qualidade
    numero_graficos INTEGER,
    numero_paginas INTEGER,
    tamanho_arquivo_kb INTEGER,
    
    -- Metadados
    tempo_geracao_segundos REAL,
    status VARCHAR(20) DEFAULT 'gerado',      -- "gerado", "enviado", "erro"
    erro_log TEXT,
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================================
-- TABELA: clientes (Preparação para Fase 2)
-- ============================================================================
CREATE TABLE clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome_empresa VARCHAR(200) NOT NULL,
    contato_nome VARCHAR(100),
    contato_email VARCHAR(100),
    setor VARCHAR(50),
    porte VARCHAR(20),
    tier_assinatura VARCHAR(20),              -- "Essencial", "Profissional", etc
    status VARCHAR(20) DEFAULT 'ativo',       -- "ativo", "cancelado", "trial"
    data_inicio DATE,
    data_fim DATE,
    preferencias JSON,                        -- Customizações do relatório
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================================
-- TABELA: envios_relatorios (Preparação para Fase 2)
-- ============================================================================
CREATE TABLE envios_relatorios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    relatorio_id INTEGER NOT NULL,
    cliente_id INTEGER NOT NULL,
    data_envio TIMESTAMP,
    status VARCHAR(20),                       -- "enviado", "aberto", "erro"
    email_subject TEXT,
    email_body TEXT,
    erro_mensagem TEXT,
    FOREIGN KEY (relatorio_id) REFERENCES relatorios_gerados(id),
    FOREIGN KEY (cliente_id) REFERENCES clientes(id)
);
```

### 4.2 Schemas de Dados (Pydantic)

```python
# src/database/schemas.py

from pydantic import BaseModel, Field, validator
from datetime import date, datetime
from typing import Optional, List, Dict
from enum import Enum

class SetorEnum(str, Enum):
    AUTOMOTIVO = "Automotivo"
    CONSUMO = "Consumo"
    QUIMICO = "Químico"         # Expansão futura
    FARMACEUTICO = "Farmacêutico"

class RegiaoEnum(str, Enum):
    ABC = "ABC Paulista"
    GRANDE_SP = "Grande São Paulo"
    GUARULHOS = "Guarulhos"
    NACIONAL = "Nacional"

class PorteEmpresaEnum(str, Enum):
    PEQUENO = "Pequeno"    # < R$50M
    MEDIO = "Médio"        # R$50M - R$500M
    GRANDE = "Grande"      # > R$500M

# ============================================================================
# Schema: Dados Brutos
# ============================================================================
class DadoBrutoCreate(BaseModel):
    fonte_id: int
    data_referencia: date
    tipo_dado: str
    setor: SetorEnum
    regiao: RegiaoEnum
    valor_numerico: Optional[float] = None
    valor_texto: Optional[str] = None
    unidade: Optional[str] = None
    payload_completo: Dict
    
    @validator('valor_numerico', 'valor_texto')
    def pelo_menos_um_valor(cls, v, values):
        if v is None and values.get('valor_numerico') is None:
            raise ValueError('Precisa ter valor_numerico OU valor_texto')
        return v

class DadoBrutoInDB(DadoBrutoCreate):
    id: int
    hash_validacao: str
    status: str
    data_coleta: datetime
    
    class Config:
        orm_mode = True

# ============================================================================
# Schema: Indicadores
# ============================================================================
class IndicadorCreate(BaseModel):
    data_referencia: date
    setor: SetorEnum
    regiao: Optional[RegiaoEnum] = None
    porte_empresa: Optional[PorteEmpresaEnum] = None
    
    # Giro
    giro_estoque: Optional[float] = Field(None, ge=0)
    cobertura_dias: Optional[float] = Field(None, ge=0)
    
    # Acuracidade
    acuracidade_media: Optional[float] = Field(None, ge=0, le=100)
    percentil_acuracidade_95: Optional[float] = Field(None, ge=0, le=100)
    percentil_acuracidade_98: Optional[float] = Field(None, ge=0, le=100)
    percentil_acuracidade_99: Optional[float] = Field(None, ge=0, le=100)
    
    # Perdas
    taxa_perdas_total: Optional[float] = Field(None, ge=0, le=100)
    perdas_obsolescencia: Optional[float] = Field(None, ge=0)
    perdas_vencimento: Optional[float] = Field(None, ge=0)
    perdas_dano: Optional[float] = Field(None, ge=0)
    perdas_roubo: Optional[float] = Field(None, ge=0)
    
    # Complementares
    investimento_wms: Optional[float] = Field(None, ge=0)
    adocao_rfid: Optional[float] = Field(None, ge=0, le=100)
    tempo_inventario_ciclico: Optional[float] = Field(None, ge=0)
    
    # Metadados
    numero_empresas_amostra: Optional[int] = Field(None, ge=1)
    fonte_calculo: Optional[str] = None
    confiabilidade: Optional[str] = Field(None, regex="^(Alta|Média|Baixa)$")

class IndicadorInDB(IndicadorCreate):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        orm_mode = True

# ============================================================================
# Schema: Benchmark
# ============================================================================
class BenchmarkCreate(BaseModel):
    periodo_inicio: date
    periodo_fim: date
    setor: SetorEnum
    regiao: Optional[RegiaoEnum] = None
    
    # Estatísticas de Giro
    giro_media: float
    giro_mediana: float
    giro_percentil_25: Optional[float] = None
    giro_percentil_75: Optional[float] = None
    giro_percentil_90: Optional[float] = None
    giro_desvio_padrao: Optional[float] = None
    
    # Estatísticas de Acuracidade
    acuracidade_media: float
    acuracidade_mediana: float
    acuracidade_percentil_75: Optional[float] = None
    acuracidade_percentil_90: Optional[float] = None
    
    # Estatísticas de Perdas
    perdas_media: float
    perdas_mediana: float
    perdas_percentil_75: Optional[float] = None
    
    # Tendências
    tendencia_giro: Optional[str] = Field(None, regex="^(Alta|Estável|Queda)$")
    variacao_trimestral_giro: Optional[float] = None
    variacao_anual_giro: Optional[float] = None
    
    numero_empresas: int = Field(ge=1)
    confidence_score: float = Field(ge=0, le=1)

class BenchmarkInDB(BenchmarkCreate):
    id: int
    created_at: datetime
    
    class Config:
        orm_mode = True

# ============================================================================
# Schema: Relatório
# ============================================================================
class RelatorioCreate(BaseModel):
    mes_referencia: date
    versao: int = 1
    tipo: str = "mensal"
    secoes_incluidas: List[str]
    insights_principais: str
    recomendacao_principal: str

class RelatorioInDB(RelatorioCreate):
    id: int
    filepath: str
    numero_graficos: int
    numero_paginas: int
    tamanho_arquivo_kb: int
    tempo_geracao_segundos: float
    status: str
    created_at: datetime
    
    class Config:
        orm_mode = True
```

---

## 5. MÓDULOS E COMPONENTES

### 5.1 MÓDULO 1: Collectors (Coleta de Dados)

#### 5.1.1 BaseCollector (Classe Abstrata)

```python
# src/collectors/base_collector.py

from abc import ABC, abstractmethod
from typing import Dict, List, Optional
from datetime import date
import hashlib
import json

class BaseCollector(ABC):
    """
    Classe base para todos os coletores de dados.
    Define interface padrão e métodos comuns.
    """
    
    def __init__(self, source_name: str, source_type: str):
        self.source_name = source_name
        self.source_type = source_type
        self.collected_data: List[Dict] = []
    
    @abstractmethod
    def collect(self, data_ref: date, **kwargs) -> List[Dict]:
        """
        Método principal de coleta. Deve ser implementado por cada coletor.
        
        Args:
            data_ref: Data de referência dos dados (mês/ano)
            **kwargs: Parâmetros específicos do coletor
        
        Returns:
            Lista de dicionários com dados brutos
        """
        pass
    
    def generate_hash(self, data: Dict) -> str:
        """Gera hash MD5 para detectar duplicatas"""
        data_string = json.dumps(data, sort_keys=True)
        return hashlib.md5(data_string.encode()).hexdigest()
    
    def validate_data(self, data: Dict) -> bool:
        """Validação básica de dados coletados"""
        required_fields = ['data_referencia', 'tipo_dado', 'setor']
        return all(field in data for field in required_fields)
    
    def save_to_database(self, db_session):
        """Salva dados coletados no banco"""
        from src.database.crud import create_dado_bruto
        
        for item in self.collected_data:
            if self.validate_data(item):
                item['hash_validacao'] = self.generate_hash(item)
                create_dado_bruto(db_session, item)
    
    def log_collection(self, success: bool, count: int, error: Optional[str] = None):
        """Log do processo de coleta"""
        from src.utils.logger import logger
        
        if success:
            logger.info(f"{self.source_name}: {count} registros coletados")
        else:
            logger.error(f"{self.source_name}: Erro na coleta - {error}")
```

#### 5.1.2 IBGE/SIDRA Collector

```python
# src/collectors/ibge_collector.py

from .base_collector import BaseCollector
from datetime import date
from typing import List, Dict
import sidrapy
import pandas as pd
from retry import retry

class IBGECollector(BaseCollector):
    """
    Coletor de dados do IBGE via API SIDRA
    """
    
    # Tabelas prioritárias
    TABELA_CAPACIDADE_ARMAZENAGEM = '1612'
    TABELA_PRODUCAO_INDUSTRIAL = '1846'
    TABELA_RECEITA_SERVICOS = '6442'
    
    def __init__(self):
        super().__init__(source_name="IBGE/SIDRA", source_type="API")
    
    @retry(tries=3, delay=2, backoff=2)
    def collect(self, data_ref: date, tabela: str = None) -> List[Dict]:
        """
        Coleta dados do SIDRA para o mês especificado
        
        Args:
            data_ref: Mês/ano de referência
            tabela: Código da tabela SIDRA (opcional, se None coleta todas)
        
        Returns:
            Lista de dados brutos
        """
        if tabela:
            tables = [tabela]
        else:
            tables = [
                self.TABELA_CAPACIDADE_ARMAZENAGEM,
                self.TABELA_PRODUCAO_INDUSTRIAL,
                self.TABELA_RECEITA_SERVICOS
            ]
        
        all_data = []
        
        for table_code in tables:
            try:
                data = self._collect_table(table_code, data_ref)
                all_data.extend(data)
            except Exception as e:
                self.log_collection(False, 0, str(e))
        
        self.collected_data = all_data
        return all_data
    
    def _collect_table(self, table_code: str, data_ref: date) -> List[Dict]:
        """Coleta uma tabela específica"""
        
        # Configurar período
        period = data_ref.strftime('%Y%m')
        
        # Fazer requisição
        df = sidrapy.get_table(
            table_code=table_code,
            territorial_level='1',  # Brasil
            ibge_territorial_code='all',
            period=period
        )
        
        # Transformar em formato padrão
        transformed = self._transform_sidra_data(df, table_code, data_ref)
        
        return transformed
    
    def _transform_sidra_data(self, df: pd.DataFrame, table_code: str, 
                              data_ref: date) -> List[Dict]:
        """
        Transforma dados do SIDRA para formato padrão
        """
        transformed = []
        
        # Lógica de transformação específica por tabela
        if table_code == self.TABELA_CAPACIDADE_ARMAZENAGEM:
            tipo_dado = "Capacidade de Armazenagem"
            setor = "Logística"
            
        elif table_code == self.TABELA_PRODUCAO_INDUSTRIAL:
            tipo_dado = "Produção Industrial"
            setor = "Automotivo"  # Filtrar depois
            
        elif table_code == self.TABELA_RECEITA_SERVICOS:
            tipo_dado = "Receita de Serviços Logísticos"
            setor = "Logística"
        
        # Processar cada linha
        for _, row in df.iterrows():
            item = {
                'data_referencia': data_ref,
                'tipo_dado': tipo_dado,
                'setor': setor,
                'regiao': self._map_regiao(row.get('Território', 'Nacional')),
                'valor_numerico': float(row.get('Valor', 0)),
                'unidade': row.get('Unidade de Medida', ''),
                'payload_completo': row.to_dict()
            }
            transformed.append(item)
        
        return transformed
    
    def _map_regiao(self, territorio: str) -> str:
        """Mapeia território do IBGE para regiões do sistema"""
        mapping = {
            'São Paulo': 'Grande São Paulo',
            'ABC Paulista': 'ABC Paulista',
            'Brasil': 'Nacional'
        }
        return mapping.get(territorio, 'Nacional')
```

#### 5.1.3 B3 Scraper (Balanços Corporativos)

```python
# src/collectors/b3_collector.py

from .base_collector import BaseCollector
from datetime import date
from typing import List, Dict
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

class B3Collector(BaseCollector):
    """
    Scraper de balanços corporativos da B3
    Foca em dados de estoque/inventário de empresas listadas
    """
    
    BASE_URL = "https://www.b3.com.br/pt_br/market-data-e-indices/"
    
    # Empresas prioritárias (automotivo + consumo)
    EMPRESAS_AUTOMOTIVO = ['PCAR3', 'MOVI3', 'RAPT4']  # Cia Hering, Lojas Renner, etc
    EMPRESAS_CONSUMO = ['ABEV3', 'JBSS3', 'BRFS3']     # Ambev, JBS, BRF
    
    def __init__(self):
        super().__init__(source_name="B3 Balanços", source_type="Scraper")
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'
        })
    
    def collect(self, data_ref: date, empresas: List[str] = None) -> List[Dict]:
        """
        Coleta dados de balanços das empresas especificadas
        
        Args:
            data_ref: Trimestre de referência
            empresas: Lista de tickers (se None, usa lista padrão)
        """
        if empresas is None:
            empresas = self.EMPRESAS_AUTOMOTIVO + self.EMPRESAS_CONSUMO
        
        all_data = []
        
        for ticker in empresas:
            try:
                data = self._scrape_empresa(ticker, data_ref)
                all_data.extend(data)
                time.sleep(2)  # Rate limiting
            except Exception as e:
                self.log_collection(False, 0, f"{ticker}: {str(e)}")
        
        self.collected_data = all_data
        return all_data
    
    def _scrape_empresa(self, ticker: str, data_ref: date) -> List[Dict]:
        """
        Scrape dados de uma empresa específica
        
        Foca em:
        - Estoque médio (Balanço Patrimonial)
        - CMV - Custo das Mercadorias Vendidas (DRE)
        - Para calcular: Giro = CMV / Estoque Médio
        """
        # URL do relatório trimestral
        url = self._build_url(ticker, data_ref)
        
        response = self.session.get(url, timeout=30)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extrair dados de estoque
        estoque_data = self._extract_estoque(soup, ticker, data_ref)
        
        return estoque_data
    
    def _build_url(self, ticker: str, data_ref: date) -> str:
        """Constrói URL do relatório trimestral"""
        # Implementação específica da B3
        trimestre = (data_ref.month - 1) // 3 + 1
        ano = data_ref.year
        return f"{self.BASE_URL}/empresas/consulta-empresa/{ticker}/trimestral/{ano}/{trimestre}"
    
    def _extract_estoque(self, soup: BeautifulSoup, ticker: str, 
                         data_ref: date) -> List[Dict]:
        """
        Extrai valores de estoque do balanço
        """
        # Procurar por "Estoques" no Balanço Patrimonial
        estoque_tag = soup.find(text=lambda t: t and 'Estoques' in t)
        
        if not estoque_tag:
            return []
        
        # Navegar para o valor numérico
        valor_estoque = self._parse_valor(estoque_tag.parent.find_next('td').text)
        
        # Procurar CMV na DRE
        cmv_tag = soup.find(text=lambda t: t and 'Custo das Mercadorias Vendidas' in t)
        valor_cmv = self._parse_valor(cmv_tag.parent.find_next('td').text) if cmv_tag else None
        
        # Determinar setor
        setor = self._classify_sector(ticker)
        
        data = [{
            'data_referencia': data_ref,
            'tipo_dado': 'Estoque Médio',
            'setor': setor,
            'regiao': 'Nacional',
            'valor_numerico': valor_estoque,
            'unidade': 'R$ mil',
            'payload_completo': {
                'ticker': ticker,
                'estoque': valor_estoque,
                'cmv': valor_cmv,
                'giro_calculado': (valor_cmv / valor_estoque) if valor_cmv and valor_estoque else None
            }
        }]
        
        return data
    
    def _parse_valor(self, text: str) -> float:
        """Converte string '1.234.567' para float"""
        clean = text.replace('.', '').replace(',', '.').strip()
        return float(clean)
    
    def _classify_sector(self, ticker: str) -> str:
        """Classifica empresa em setor"""
        if ticker in self.EMPRESAS_AUTOMOTIVO:
            return 'Automotivo'
        elif ticker in self.EMPRESAS_CONSUMO:
            return 'Consumo'
        return 'Outros'
```

---

## 6. PIPELINES DE PROCESSAMENTO (Resumo Executivo)

### 6.1 Módulo de Processamento

**Objetivo:** Transformar dados brutos em indicadores e benchmarks

**Componentes principais:**
- `data_cleaner.py`: Remove duplicatas, outliers, padroniza formatos
- `indicator_calculator.py`: Calcula giro, acuracidade, perdas por setor/região
- `benchmark_engine.py`: Agrega médias, percentis, tendências
- `trend_analyzer.py`: Identifica padrões (alta, estável, queda)

**Fluxo:**
```
dados_brutos → limpeza → cálculo KPIs → agregação benchmarks → armazenamento
```

**Principais funções:**
- `calculate_giro_estoque(df)`: CMV médio / Estoque médio
- `calculate_acuracidade_stats(df)`: Média, percentil 95/98/99
- `calculate_perdas_breakdown(df)`: Obsolescência, vencimento, dano, roubo
- `generate_benchmark(periodo, setor)`: Estatísticas agregadas

**Tecnologias:** pandas, numpy, scipy.stats

---

## 7. GERAÇÃO DE RELATÓRIOS (Resumo Executivo)

### 7.1 Módulo de Geração

**Objetivo:** Produzir PDF profissional de 10-12 páginas

**Componentes:**
- `pdf_generator.py`: Orquestra geração usando ReportLab
- `chart_generator.py`: Cria gráficos com matplotlib/plotly
- `insight_generator.py`: Gera textos de insights usando templates
- Templates Jinja2 para cada seção do relatório

**Estrutura do PDF:**
1. Capa com logo LogiNexo
2. Resumo Executivo (1 pág)
3. Giro de Estoque (2-3 págs)
4. Acuracidade (2 págs)
5. Perdas e Obsolescência (2 págs)
6. Indicadores Complementares (1-2 págs)
7. Tendências e Recomendações (1 pág)

**Gráficos principais:**
- Evolução trimestral de giro (linha)
- Comparação setorial (barras)
- Distribuição de acuracidade (histograma)
- Breakdown de perdas (pizza)

**Tecnologias:** ReportLab, matplotlib, Jinja2

---

## 8. DASHBOARD STREAMLIT (Resumo Executivo)

### 8.1 Interface Web

**Objetivo:** Painel de controle para operação do sistema

**Páginas:**
1. **Coleta**: Trigger manual de coleta, status das fontes
2. **Processamento**: Visualizar dados, rodar cálculos
3. **Relatórios**: Gerar PDF, preview, histórico
4. **Configurações**: Settings gerais, fontes de dados

**Funcionalidades principais:**
- Botão "Coletar Dados do Mês" (executa todos coletores)
- Tabela interativa com dados brutos/processados
- Preview de gráficos antes de gerar PDF
- Download de datasets em Excel
- Logs em tempo real

**Acesso:** `streamlit run src/dashboard/app.py` → http://localhost:8501

**Tecnologias:** Streamlit, plotly, streamlit-aggrid

---

## 9. AUTOMAÇÃO E AGENDAMENTO (Resumo Executivo)

### 9.1 Scheduler

**Objetivo:** Executar coleta e processamento automaticamente

**Jobs configurados:**
- **Coleta Mensal**: Todo dia 5 às 08:00 (dados do mês anterior já disponíveis)
- **Processamento**: Logo após coleta terminar
- **Backup**: Toda segunda-feira às 02:00
- **Limpeza de cache**: Mensal

**Tecnologia:** APScheduler (roda como daemon em background)

**Comandos:**
```bash
python scripts/start_scheduler.py     # Inicia scheduler
python scripts/stop_scheduler.py      # Para scheduler
python scripts/trigger_collection.py  # Força coleta manual
```

**Notificações:** Email via SMTP (Gmail) quando:
- Coleta completada com sucesso
- Erro em algum coletor
- Relatório gerado e pronto para envio

---

## 10. DEPLOY E INFRAESTRUTURA (Resumo Executivo)

### 10.1 Fase 1 - Local (MVP)

**Setup:**
- Sistema roda 100% na máquina do Fagner (Linux Mint)
- Banco: SQLite em `/data/database/loginexo.db`
- Dashboard: localhost (acesso apenas local)
- Relatórios: salvos em `/outputs/`

**Backup:**
- Script manual: `python scripts/backup_database.py`
- Cópia para Google Drive via CLI (rclone)

### 10.2 Fase 2 - Cloud (Escala)

**Quando migrar:** > 15 clientes ou MRR > R$5k

**Infraestrutura sugerida:**
- **Dashboard**: Streamlit Cloud (free tier) ou Railway
- **Banco de Dados**: Supabase (PostgreSQL) ou Railway
- **Scrapers**: AWS Lambda ou Google Cloud Functions
- **Storage**: Google Cloud Storage (relatórios PDF)
- **Email**: SendGrid ou Mailgun API

**Custo estimado:** R$50-150/mês (até 50 clientes)

---

## 11. ROADMAP TÉCNICO

### 11.1 Fase 0 - Setup Inicial (Esta Semana)

**Entregas:**
- [x] PRD completo
- [x] SPECS (este documento)
- [ ] Estrutura de pastas criada
- [ ] Banco de dados SQLite configurado
- [ ] requirements.txt com todas dependências
- [ ] README com instruções de instalação

**Tempo estimado:** 4-6 horas

---

### 11.2 Fase 1 - MVP Funcional (Semanas 1-4)

**Semana 1: Coleta de Dados**
- [ ] Coletor IBGE/SIDRA funcionando
- [ ] Coletor B3 (balanços) funcionando
- [ ] Dados salvos no SQLite
- [ ] Script `collect_monthly.py` executável

**Semana 2: Processamento**
- [ ] Limpeza de dados implementada
- [ ] Cálculo de giro de estoque
- [ ] Cálculo de acuracidade (benchmarks)
- [ ] Cálculo de perdas

**Semana 3: Geração de Relatórios**
- [ ] Template PDF básico
- [ ] Seção de Giro implementada
- [ ] Seção de Acuracidade implementada
- [ ] Gráficos funcionando

**Semana 4: Dashboard e Refinamento**
- [ ] Streamlit dashboard básico
- [ ] Testes end-to-end
- [ ] Documentação de uso
- [ ] Primeiro relatório mockup gerado

---

### 11.3 Fase 2 - Validação de Mercado (Meses 2-4)

**Melhorias técnicas:**
- [ ] Adicionar mais fontes de dados (FGV, CNI)
- [ ] Melhorar design do PDF (contratar designer?)
- [ ] Adicionar seção de Perdas completa
- [ ] Automatizar envio de emails

**Métricas de qualidade:**
- Tempo de geração < 8h de trabalho
- Zero erros em coleta (retry automático)
- Relatório gerado em < 10min (pós-coleta)

---

### 11.4 Fase 3 - Escala (Meses 5-12)

**Expansões:**
- [ ] Adicionar setor Químico/Farmacêutico
- [ ] Implementar Opção A: Índice Custo Armazenagem
- [ ] Implementar Opção C: Barômetro Logístico
- [ ] Dashboard online para clientes (self-service)
- [ ] API para integrações

**Infraestrutura:**
- [ ] Migrar para cloud (Fase 2)
- [ ] PostgreSQL em produção
- [ ] CI/CD pipeline (GitHub Actions)
- [ ] Monitoramento (Sentry para erros)

---

## 12. ANEXOS

### 12.1 Comandos Principais

```bash
# Setup inicial (uma vez)
python scripts/setup_initial.py

# Ativar ambiente virtual
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Rodar dashboard
streamlit run src/dashboard/app.py

# Coleta manual
python scripts/collect_monthly.py --mes 2026-02

# Gerar relatório
python scripts/generate_report.py --mes 2026-02 --output outputs/

# Testes
pytest tests/
```

### 12.2 Estrutura de Configuração (config.yaml)

```yaml
# config.yaml

project:
  name: "LogiNexo - Monitor de Inventário"
  version: "1.0.0"
  environment: "development"  # development, production

database:
  path: "data/database/loginexo.db"
  backup_path: "data/backups/"
  
collectors:
  ibge:
    enabled: true
    retry_attempts: 3
    timeout: 30
    tables:
      - "1612"  # Capacidade armazenagem
      - "1846"  # Produção industrial
      - "6442"  # Receita serviços
  
  b3:
    enabled: true
    rate_limit_seconds: 2
    empresas_automotivo:
      - "PCAR3"
      - "MOVI3"
    empresas_consumo:
      - "ABEV3"
      - "JBSS3"

processors:
  outlier_detection:
    enabled: true
    method: "iqr"  # iqr, zscore
    threshold: 1.5
  
  benchmark:
    min_sample_size: 5
    confidence_threshold: 0.7

generators:
  pdf:
    template: "templates/relatorio_base.html"
    page_size: "A4"
    logo_path: "assets/loginexo_logo.png"
    color_scheme: "azul_escuro"
  
  charts:
    style: "seaborn"
    dpi: 300
    format: "png"

scheduler:
  enabled: false  # true em produção
  timezone: "America/Sao_Paulo"
  jobs:
    coleta_mensal:
      day: 5
      hour: 8
      minute: 0
    backup_semanal:
      day_of_week: "mon"
      hour: 2
      minute: 0

notifications:
  email:
    enabled: false
    smtp_server: "smtp.gmail.com"
    smtp_port: 587
    from_email: "loginexo@gmail.com"
    # Senha deve estar em .env

logging:
  level: "INFO"  # DEBUG, INFO, WARNING, ERROR
  file: "logs/loginexo.log"
  max_bytes: 10485760  # 10MB
  backup_count: 5
```

### 12.3 Variáveis de Ambiente (.env)

```bash
# .env (não commitar no git!)

# Database
DATABASE_URL=sqlite:///data/database/loginexo.db

# Email/SMTP
SMTP_EMAIL=seu_email@gmail.com
SMTP_PASSWORD=sua_senha_app

# APIs (se necessário)
IBGE_API_KEY=  # Não precisa por enquanto
FGV_API_KEY=   # Não precisa

# Sentry (monitoramento de erros - Fase 2)
SENTRY_DSN=

# Ambiente
ENVIRONMENT=development
```

---

## 13. CRITÉRIOS DE SUCESSO TÉCNICO

### 13.1 Fase 1 (MVP)

**Deve ser capaz de:**
- ✅ Coletar dados de pelo menos 2 fontes (IBGE + B3)
- ✅ Armazenar dados no SQLite sem duplicatas
- ✅ Calcular giro de estoque para setor Automotivo e Consumo
- ✅ Gerar PDF de 8+ páginas com gráficos
- ✅ Rodar `generate_report.py` e obter PDF válido em < 15min

**Métricas de qualidade:**
- Zero crashes em execução normal
- Logs claros para debugging
- Código com docstrings em funções principais
- README permite instalar e rodar sem ajuda

---

### 13.2 Fase 2 (Validação)

**Melhorias esperadas:**
- Tempo de geração < 8h trabalho total
- 70% de automação na coleta
- Dashboard Streamlit funcional
- Envio de email automatizado

**Métricas de negócio:**
- 5+ clientes usando relatório
- NPS > 8/10
- Zero reclamações sobre qualidade dos dados

---

## 14. PRÓXIMOS PASSOS IMEDIATOS

**AGORA (Próximas 2 horas):**
1. ✅ PRD lido e entendido
2. ✅ SPECS criado (este documento)
3. ⏳ Executar PROMPT 1 no Antigravity (criar estrutura)
4. ⏳ Verificar estrutura criada
5. ⏳ Rodar `setup_initial.py`

**HOJE (Próximas 4-6 horas):**
1. Implementar coletor IBGE básico
2. Criar banco SQLite com tabelas principais
3. Testar coleta e armazenamento
4. Commit inicial no Git

**ESTA SEMANA:**
1. Completar Fase 1 Semana 1 (Coleta)
2. Iniciar Fase 1 Semana 2 (Processamento)
3. Produzir primeiro dataset processado

---

**FIM DO SPECS v1.0 (Resumo Executivo)**

**Documento completo:** Seções 1-5 detalhadas + Seções 6-14 em resumo executivo

**Próxima ação:** Executar PROMPT 1 para criar estrutura do projeto no Antigravity

---

*Criado por: MAX (Agente de Projetos & Arquiteto de Sistemas)*  
*Data: Fevereiro 2026*  
*Versão: 1.0*