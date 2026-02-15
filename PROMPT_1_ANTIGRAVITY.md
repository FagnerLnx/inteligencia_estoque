# PROMPT 1: SETUP INICIAL DO PROJETO LOGINEXO

## CONTEXTO

Você é um agente de desenvolvimento Python especializado em projetos de data science e automação.

Vou criar um sistema chamado **LogiNexo - Monitor de Inventário** que coleta dados públicos (IBGE, B3, FGV), processa indicadores logísticos (giro de estoque, acuracidade, perdas) e gera relatórios em PDF.

O operador é **leigo em programação**, então o sistema precisa ser simples de usar via scripts CLI e dashboard Streamlit.

---

## TAREFA

Crie a estrutura COMPLETA do projeto conforme especificado abaixo.

**Modo de execução:** Agent-Assisted (me mostre o que criou antes de prosseguir)

**Workspace:** `/home/casa/inteligencia_estoque`

---

## ESTRUTURA DE PASTAS A CRIAR

```
loginexo/
│
├── README.md
├── requirements.txt
├── config.yaml
├── .env.example
├── .gitignore
│
├── src/
│   ├── __init__.py
│   │
│   ├── collectors/
│   │   ├── __init__.py
│   │   ├── base_collector.py
│   │   ├── ibge_collector.py
│   │   ├── fgv_collector.py
│   │   ├── b3_collector.py
│   │   ├── custom_scrapers/
│   │   │   ├── __init__.py
│   │   │   ├── ilos_scraper.py
│   │   │   ├── cni_scraper.py
│   │   │   └── antt_scraper.py
│   │   └── schemas/
│   │       ├── __init__.py
│   │       └── raw_data_schema.py
│   │
│   ├── processors/
│   │   ├── __init__.py
│   │   ├── data_cleaner.py
│   │   ├── indicator_calculator.py
│   │   ├── benchmark_engine.py
│   │   ├── trend_analyzer.py
│   │   └── utils/
│   │       ├── __init__.py
│   │       ├── outlier_detection.py
│   │       └── missing_data_handler.py
│   │
│   ├── generators/
│   │   ├── __init__.py
│   │   ├── pdf_generator.py
│   │   ├── chart_generator.py
│   │   ├── insight_generator.py
│   │   ├── templates/
│   │   │   ├── relatorio_base.html
│   │   │   ├── secao_giro.html
│   │   │   ├── secao_acuracidade.html
│   │   │   └── secao_perdas.html
│   │   └── styles/
│   │       └── loginexo_theme.css
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── crud.py
│   │   ├── migrations/
│   │   │   └── alembic/
│   │   └── queries/
│   │       ├── __init__.py
│   │       └── benchmark_queries.py
│   │
│   ├── dashboard/
│   │   ├── __init__.py
│   │   ├── app.py
│   │   ├── pages/
│   │   │   ├── __init__.py
│   │   │   ├── 1_coleta.py
│   │   │   ├── 2_processamento.py
│   │   │   ├── 3_relatorios.py
│   │   │   └── 4_configuracoes.py
│   │   └── components/
│   │       ├── __init__.py
│   │       ├── data_viewer.py
│   │       ├── chart_widgets.py
│   │       └── export_buttons.py
│   │
│   ├── orchestrator/
│   │   ├── __init__.py
│   │   ├── scheduler.py
│   │   ├── job_definitions.py
│   │   └── notifications.py
│   │
│   └── utils/
│       ├── __init__.py
│       ├── logger.py
│       ├── config_loader.py
│       ├── validators.py
│       └── helpers.py
│
├── data/
│   ├── raw/
│   │   ├── ibge/
│   │   ├── fgv/
│   │   └── b3/
│   ├── processed/
│   ├── cache/
│   └── database/
│
├── outputs/
│   ├── .gitkeep
│   └── README.md
│
├── tests/
│   ├── __init__.py
│   ├── unit/
│   │   ├── __init__.py
│   │   ├── test_collectors.py
│   │   ├── test_processors.py
│   │   └── test_generators.py
│   ├── integration/
│   │   ├── __init__.py
│   │   └── test_full_pipeline.py
│   └── fixtures/
│       ├── __init__.py
│       └── sample_data.json
│
├── scripts/
│   ├── setup_initial.py
│   ├── collect_monthly.py
│   ├── generate_report.py
│   ├── backup_database.py
│   └── export_data.py
│
├── docs/
│   └── USER_GUIDE.md
│
├── logs/
│   └── .gitkeep
│
└── assets/
    └── loginexo_logo.png
```

---

## CONTEÚDO DOS ARQUIVOS PRINCIPAIS

### 1. README.md

```markdown
# LogiNexo - Monitor de Inventário

Sistema automatizado para coleta, processamento e geração de relatórios sobre gestão de estoque e inventário no Brasil.

## Instalação

1. Clone o repositório
2. Crie ambiente virtual: `python3 -m venv venv`
3. Ative: `source venv/bin/activate`
4. Instale dependências: `pip install -r requirements.txt`
5. Configure: `cp .env.example .env` e edite com suas credenciais
6. Setup inicial: `python scripts/setup_initial.py`

## Uso Rápido

### Via Dashboard (Recomendado)
```bash
streamlit run src/dashboard/app.py
```
Acesse: http://localhost:8501

### Via Scripts CLI

**Coletar dados do mês:**
```bash
python scripts/collect_monthly.py --mes 2026-02
```

**Gerar relatório:**
```bash
python scripts/generate_report.py --mes 2026-02
```

**Backup do banco:**
```bash
python scripts/backup_database.py
```

## Estrutura

- `src/collectors/` - Coleta de dados (IBGE, B3, FGV)
- `src/processors/` - Processamento e cálculo de KPIs
- `src/generators/` - Geração de relatórios PDF
- `src/dashboard/` - Interface Streamlit
- `data/` - Armazenamento de dados
- `outputs/` - Relatórios gerados

## Documentação

Ver `docs/USER_GUIDE.md` para guia completo de uso.

## Tecnologias

Python 3.10+ | SQLite | Streamlit | ReportLab | pandas | matplotlib

## Autor

Fagner Peçanha de Oliveira  
LogiNexo - Conectando Dados a Decisões Logísticas
```

---

### 2. requirements.txt

```txt
# Core Data Processing
pandas==2.1.4
numpy==1.26.2
scipy==1.11.4

# Data Collection
requests==2.31.0
beautifulsoup4==4.12.0
lxml==5.1.0
selenium==4.16.0
sidrapy==0.1.9

# Database
sqlalchemy==2.0.23
alembic==1.13.0

# PDF Generation
reportlab==4.0.7
weasyprint==60.1
jinja2==3.1.2

# Charts and Visualization
matplotlib==3.8.2
plotly==5.18.0
seaborn==0.13.0

# Dashboard
streamlit==1.29.0
streamlit-aggrid==0.3.4

# Automation
apscheduler==3.10.4

# Utilities
python-dotenv==1.0.0
pyyaml==6.0.1
loguru==0.7.2
tqdm==4.66.1
python-dateutil==2.8.2
retry==0.9.2
openpyxl==3.1.2

# Data Validation
pydantic==2.5.3

# Development
pytest==7.4.3
black==23.12.0
flake8==6.1.0
mypy==1.7.1
```

---

### 3. config.yaml

```yaml
# LogiNexo - Configurações Globais

project:
  name: "LogiNexo - Monitor de Inventário"
  version: "1.0.0"
  environment: "development"

database:
  path: "data/database/loginexo.db"
  backup_path: "data/backups/"
  
collectors:
  ibge:
    enabled: true
    retry_attempts: 3
    timeout: 30
    tables:
      - "1612"
      - "1846"
      - "6442"
  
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
    method: "iqr"
    threshold: 1.5
  
  benchmark:
    min_sample_size: 5
    confidence_threshold: 0.7

generators:
  pdf:
    template: "templates/relatorio_base.html"
    page_size: "A4"
    color_scheme: "azul_escuro"
  
  charts:
    style: "seaborn"
    dpi: 300
    format: "png"

scheduler:
  enabled: false
  timezone: "America/Sao_Paulo"

logging:
  level: "INFO"
  file: "logs/loginexo.log"
  max_bytes: 10485760
  backup_count: 5
```

---

### 4. .env.example

```bash
# LogiNexo - Variáveis de Ambiente
# Copie para .env e preencha com seus dados

# Database
DATABASE_URL=sqlite:///data/database/loginexo.db

# Email/SMTP (opcional - para automação futura)
SMTP_EMAIL=seu_email@gmail.com
SMTP_PASSWORD=

# Ambiente
ENVIRONMENT=development
```

---

### 5. .gitignore

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/

# IDEs
.vscode/
.idea/
*.swp
*.swo

# Dados e outputs
data/raw/*
data/processed/*
data/cache/*
data/database/*.db
data/backups/*
outputs/*
!outputs/.gitkeep

# Logs
logs/*.log

# Secrets
.env
*.key
*.pem

# OS
.DS_Store
Thumbs.db

# Testes
.pytest_cache/
.coverage
htmlcov/
```

---

### 6. src/utils/logger.py

```python
"""
Configuração centralizada de logging para o sistema LogiNexo
"""

from loguru import logger
import sys
from pathlib import Path

# Configurar diretório de logs
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

# Remover handler padrão
logger.remove()

# Handler para console (INFO e acima)
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>",
    level="INFO",
    colorize=True
)

# Handler para arquivo (DEBUG e acima)
logger.add(
    LOG_DIR / "loginexo.log",
    rotation="10 MB",
    retention="30 days",
    compression="zip",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level="DEBUG"
)

# Handler para erros (ERROR e acima)
logger.add(
    LOG_DIR / "errors.log",
    rotation="5 MB",
    retention="60 days",
    compression="zip",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level="ERROR"
)

__all__ = ["logger"]
```

---

### 7. src/utils/config_loader.py

```python
"""
Carregador de configurações do config.yaml
"""

import yaml
from pathlib import Path
from typing import Any, Dict

class ConfigLoader:
    """Carrega e gerencia configurações do projeto"""
    
    def __init__(self, config_path: str = "config.yaml"):
        self.config_path = Path(config_path)
        self._config: Dict[str, Any] = {}
        self.load()
    
    def load(self):
        """Carrega configurações do arquivo YAML"""
        if not self.config_path.exists():
            raise FileNotFoundError(f"Config file not found: {self.config_path}")
        
        with open(self.config_path, 'r', encoding='utf-8') as f:
            self._config = yaml.safe_load(f)
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Obtém valor de configuração usando dot notation
        
        Exemplo:
            config.get('database.path')
            config.get('collectors.ibge.enabled', default=True)
        """
        keys = key.split('.')
        value = self._config
        
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
                if value is None:
                    return default
            else:
                return default
        
        return value
    
    @property
    def all(self) -> Dict[str, Any]:
        """Retorna todas as configurações"""
        return self._config


# Instância global
config = ConfigLoader()

__all__ = ["config", "ConfigLoader"]
```

---

### 8. scripts/setup_initial.py

```python
#!/usr/bin/env python3
"""
Script de configuração inicial do LogiNexo

Executa:
1. Cria pastas necessárias
2. Inicializa banco de dados SQLite
3. Testa conexão com APIs
4. Gera arquivo .env se não existir
"""

import sys
from pathlib import Path
import shutil

# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.utils.logger import logger
from src.database.models import init_database


def create_directories():
    """Cria estrutura de diretórios"""
    logger.info("Criando diretórios...")
    
    dirs = [
        "data/raw/ibge",
        "data/raw/fgv",
        "data/raw/b3",
        "data/processed",
        "data/cache",
        "data/database",
        "data/backups",
        "outputs",
        "logs",
        "assets"
    ]
    
    for dir_path in dirs:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
        logger.debug(f"✓ {dir_path}")
    
    logger.success("Diretórios criados com sucesso!")


def setup_env_file():
    """Cria arquivo .env a partir do .env.example"""
    logger.info("Configurando .env...")
    
    env_example = Path(".env.example")
    env_file = Path(".env")
    
    if env_file.exists():
        logger.warning(".env já existe, pulando...")
        return
    
    if not env_example.exists():
        logger.error(".env.example não encontrado!")
        return
    
    shutil.copy(env_example, env_file)
    logger.success(".env criado! EDITE com suas credenciais.")


def initialize_database():
    """Inicializa banco de dados SQLite"""
    logger.info("Inicializando banco de dados...")
    
    try:
        init_database()
        logger.success("Banco de dados criado com sucesso!")
    except Exception as e:
        logger.error(f"Erro ao criar banco: {e}")
        raise


def test_dependencies():
    """Testa se dependências principais estão instaladas"""
    logger.info("Verificando dependências...")
    
    required = [
        "pandas",
        "sqlalchemy",
        "requests",
        "streamlit",
        "reportlab"
    ]
    
    missing = []
    
    for pkg in required:
        try:
            __import__(pkg)
            logger.debug(f"✓ {pkg}")
        except ImportError:
            missing.append(pkg)
            logger.warning(f"✗ {pkg} não encontrado")
    
    if missing:
        logger.error(f"Dependências faltando: {', '.join(missing)}")
        logger.info("Execute: pip install -r requirements.txt")
        sys.exit(1)
    
    logger.success("Todas dependências instaladas!")


def main():
    """Função principal"""
    logger.info("=" * 60)
    logger.info("LogiNexo - Setup Inicial")
    logger.info("=" * 60)
    
    try:
        test_dependencies()
        create_directories()
        setup_env_file()
        initialize_database()
        
        logger.info("=" * 60)
        logger.success("Setup concluído com sucesso!")
        logger.info("=" * 60)
        logger.info("\nPróximos passos:")
        logger.info("1. Edite o arquivo .env com suas credenciais")
        logger.info("2. Execute: streamlit run src/dashboard/app.py")
        logger.info("3. Ou: python scripts/collect_monthly.py --mes 2026-02")
        
    except Exception as e:
        logger.error(f"Erro durante setup: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

---

### 9. src/database/models.py

```python
"""
Modelos SQLAlchemy para o banco de dados LogiNexo
"""

from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Boolean, Text, Date, JSON, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
from pathlib import Path

Base = declarative_base()


class FonteDados(Base):
    """Catálogo de fontes de dados"""
    __tablename__ = 'fontes_dados'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    tipo = Column(String(50), nullable=False)
    url_base = Column(Text)
    frequencia_atualizacao = Column(String(20))
    ultima_coleta = Column(DateTime)
    ativo = Column(Boolean, default=True)
    metadados = Column(JSON)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    # Relacionamento
    dados_brutos = relationship("DadoBruto", back_populates="fonte")


class DadoBruto(Base):
    """Dados brutos coletados"""
    __tablename__ = 'dados_brutos'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    fonte_id = Column(Integer, ForeignKey('fontes_dados.id'), nullable=False)
    data_referencia = Column(Date, nullable=False)
    tipo_dado = Column(String(100))
    setor = Column(String(50))
    regiao = Column(String(50))
    valor_numerico = Column(Float)
    valor_texto = Column(Text)
    unidade = Column(String(20))
    payload_completo = Column(JSON)
    hash_validacao = Column(String(64), unique=True)
    status = Column(String(20), default='coletado')
    data_coleta = Column(DateTime, default=datetime.now)
    
    # Relacionamento
    fonte = relationship("FonteDados", back_populates="dados_brutos")


class Indicador(Base):
    """KPIs calculados"""
    __tablename__ = 'indicadores'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    data_referencia = Column(Date, nullable=False)
    setor = Column(String(50), nullable=False)
    regiao = Column(String(50))
    porte_empresa = Column(String(20))
    
    # Giro
    giro_estoque = Column(Float)
    cobertura_dias = Column(Float)
    
    # Acuracidade
    acuracidade_media = Column(Float)
    percentil_acuracidade_95 = Column(Float)
    percentil_acuracidade_98 = Column(Float)
    percentil_acuracidade_99 = Column(Float)
    
    # Perdas
    taxa_perdas_total = Column(Float)
    perdas_obsolescencia = Column(Float)
    perdas_vencimento = Column(Float)
    perdas_dano = Column(Float)
    perdas_roubo = Column(Float)
    
    # Complementares
    investimento_wms = Column(Float)
    adocao_rfid = Column(Float)
    tempo_inventario_ciclico = Column(Float)
    
    # Metadados
    numero_empresas_amostra = Column(Integer)
    fonte_calculo = Column(Text)
    confiabilidade = Column(String(20))
    
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)


class Benchmark(Base):
    """Benchmarks setoriais"""
    __tablename__ = 'benchmarks'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    periodo_inicio = Column(Date, nullable=False)
    periodo_fim = Column(Date, nullable=False)
    setor = Column(String(50), nullable=False)
    regiao = Column(String(50))
    
    # Estatísticas Giro
    giro_media = Column(Float)
    giro_mediana = Column(Float)
    giro_percentil_25 = Column(Float)
    giro_percentil_75 = Column(Float)
    giro_percentil_90 = Column(Float)
    giro_desvio_padrao = Column(Float)
    
    # Estatísticas Acuracidade
    acuracidade_media = Column(Float)
    acuracidade_mediana = Column(Float)
    acuracidade_percentil_75 = Column(Float)
    acuracidade_percentil_90 = Column(Float)
    
    # Estatísticas Perdas
    perdas_media = Column(Float)
    perdas_mediana = Column(Float)
    perdas_percentil_75 = Column(Float)
    
    # Tendências
    tendencia_giro = Column(String(20))
    variacao_trimestral_giro = Column(Float)
    variacao_anual_giro = Column(Float)
    
    numero_empresas = Column(Integer)
    confidence_score = Column(Float)
    
    created_at = Column(DateTime, default=datetime.now)


class RelatorioGerado(Base):
    """Histórico de relatórios"""
    __tablename__ = 'relatorios_gerados'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    mes_referencia = Column(Date, nullable=False)
    versao = Column(Integer, default=1)
    tipo = Column(String(50), default='mensal')
    filepath = Column(Text, nullable=False)
    
    secoes_incluidas = Column(JSON)
    insights_principais = Column(Text)
    recomendacao_principal = Column(Text)
    
    numero_graficos = Column(Integer)
    numero_paginas = Column(Integer)
    tamanho_arquivo_kb = Column(Integer)
    
    tempo_geracao_segundos = Column(Float)
    status = Column(String(20), default='gerado')
    erro_log = Column(Text)
    
    created_at = Column(DateTime, default=datetime.now)


# Função de inicialização
def init_database(db_path: str = "data/database/loginexo.db"):
    """Cria todas as tabelas no banco de dados"""
    
    # Garantir que diretório existe
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    
    # Criar engine
    engine = create_engine(f'sqlite:///{db_path}', echo=False)
    
    # Criar todas as tabelas
    Base.metadata.create_all(engine)
    
    return engine


def get_session(db_path: str = "data/database/loginexo.db"):
    """Retorna sessão do banco de dados"""
    engine = create_engine(f'sqlite:///{db_path}', echo=False)
    Session = sessionmaker(bind=engine)
    return Session()
```

---

## INSTRUÇÕES FINAIS

1. **Crie TODA a estrutura de pastas** conforme especificado
2. **Crie TODOS os arquivos** listados acima com o conteúdo fornecido
3. Para pastas vazias, crie arquivo `.gitkeep` dentro
4. Para arquivos `__init__.py` vazios, deixe apenas o comentário:
   ```python
   # LogiNexo - [Nome do Módulo]
   ```

5. **Após criar tudo, me mostre:**
   - Árvore de diretórios criada (comando `tree` ou `find`)
   - Confirmação de que todos arquivos principais foram criados
   - Tamanho total do projeto

6. **NÃO execute** o script `setup_initial.py` ainda. Apenas crie os arquivos.

---

**Modo:** Agent-Assisted  
**Verificação:** Me mostre a estrutura criada antes de considerar completo

**PODE COMEÇAR!** 🚀
