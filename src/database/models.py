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
