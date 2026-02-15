# PROMPT 2: IMPLEMENTAR COLETORES DE DADOS

## CONTEXTO

Você está desenvolvendo o sistema **LogiNexo - Monitor de Inventário**.

A estrutura do projeto já está criada. Agora vamos implementar os **coletores de dados** que buscam informações públicas sobre gestão de estoque e inventário.

**Workspace:** `/home/casa/inteligencia_estoque`

**Objetivo:** Criar coletores funcionais para 4 fontes de dados principais.

---

## FONTES DE DADOS A IMPLEMENTAR

### 1. IBGE/SIDRA (API Oficial)
- **Biblioteca:** sidrapy (já instalada)
- **Dados:** Capacidade de armazenagem, produção industrial, receita de serviços
- **Tabelas:** 1612, 1846, 6442

### 2. B3 (Balanços Corporativos)
- **Método:** Web scraping
- **Dados:** Estoque médio, CMV de empresas listadas
- **Setores:** Automotivo e Consumo

### 3. FGV/IBRE (Índices Econômicos)
- **Método:** API/Scraping
- **Dados:** Índices de preços, sondagem industrial
- **Foco:** Inflação, custo logístico

### 4. CNI (Confederação Nacional da Indústria)
- **Método:** Web scraping
- **Dados:** Pesquisas setoriais, indicadores industriais
- **Foco:** Utilização de capacidade instalada

---

## TAREFA 1: IMPLEMENTAR BASE_COLLECTOR.PY

**Arquivo:** `src/collectors/base_collector.py`

**Objetivo:** Classe abstrata base para todos os coletores

```python
"""
Base Collector - Classe abstrata para todos os coletores de dados
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional
from datetime import date, datetime
import hashlib
import json
from pathlib import Path

from src.utils.logger import logger
from src.database.models import get_session, DadoBruto, FonteDados


class BaseCollector(ABC):
    """
    Classe base para todos os coletores de dados.
    Define interface padrão e métodos comuns.
    """
    
    def __init__(self, source_name: str, source_type: str, url_base: str = None):
        """
        Inicializa o coletor
        
        Args:
            source_name: Nome da fonte (ex: "IBGE/SIDRA")
            source_type: Tipo ("API", "Scraper", "Manual")
            url_base: URL base da fonte
        """
        self.source_name = source_name
        self.source_type = source_type
        self.url_base = url_base
        self.collected_data: List[Dict] = []
        
        # Garantir que fonte existe no banco
        self._register_source()
        
        logger.info(f"Coletor {source_name} inicializado")
    
    def _register_source(self):
        """Registra ou atualiza a fonte no banco de dados"""
        session = get_session()
        
        try:
            fonte = session.query(FonteDados).filter_by(
                nome=self.source_name
            ).first()
            
            if not fonte:
                fonte = FonteDados(
                    nome=self.source_name,
                    tipo=self.source_type,
                    url_base=self.url_base,
                    ativo=True
                )
                session.add(fonte)
                session.commit()
                logger.info(f"Fonte {self.source_name} registrada no banco")
            
            self.fonte_id = fonte.id
            
        except Exception as e:
            logger.error(f"Erro ao registrar fonte: {e}")
            session.rollback()
        finally:
            session.close()
    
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
        """
        Gera hash MD5 para detectar duplicatas
        
        Args:
            data: Dicionário com dados
            
        Returns:
            Hash MD5 string
        """
        # Remover campos que mudam (como timestamps)
        data_copy = data.copy()
        data_copy.pop('data_coleta', None)
        data_copy.pop('id', None)
        
        data_string = json.dumps(data_copy, sort_keys=True, default=str)
        return hashlib.md5(data_string.encode()).hexdigest()
    
    def validate_data(self, data: Dict) -> bool:
        """
        Validação básica de dados coletados
        
        Args:
            data: Dicionário com dados
            
        Returns:
            True se válido, False caso contrário
        """
        required_fields = ['data_referencia', 'tipo_dado', 'setor']
        
        # Verificar campos obrigatórios
        if not all(field in data for field in required_fields):
            logger.warning(f"Dados inválidos - campos faltando: {data}")
            return False
        
        # Pelo menos um valor deve existir
        if data.get('valor_numerico') is None and not data.get('valor_texto'):
            logger.warning(f"Dados inválidos - sem valor: {data}")
            return False
        
        return True
    
    def save_to_database(self) -> int:
        """
        Salva dados coletados no banco de dados
        
        Returns:
            Número de registros salvos
        """
        if not self.collected_data:
            logger.warning(f"{self.source_name}: Nenhum dado para salvar")
            return 0
        
        session = get_session()
        saved_count = 0
        duplicate_count = 0
        
        try:
            for item in self.collected_data:
                # Validar dados
                if not self.validate_data(item):
                    continue
                
                # Gerar hash
                data_hash = self.generate_hash(item)
                
                # Verificar duplicata
                exists = session.query(DadoBruto).filter_by(
                    hash_validacao=data_hash
                ).first()
                
                if exists:
                    duplicate_count += 1
                    continue
                
                # Criar registro
                dado = DadoBruto(
                    fonte_id=self.fonte_id,
                    data_referencia=item['data_referencia'],
                    tipo_dado=item['tipo_dado'],
                    setor=item['setor'],
                    regiao=item.get('regiao', 'Nacional'),
                    valor_numerico=item.get('valor_numerico'),
                    valor_texto=item.get('valor_texto'),
                    unidade=item.get('unidade'),
                    payload_completo=item.get('payload_completo', {}),
                    hash_validacao=data_hash,
                    status='coletado'
                )
                
                session.add(dado)
                saved_count += 1
            
            session.commit()
            
            logger.success(
                f"{self.source_name}: {saved_count} novos registros salvos, "
                f"{duplicate_count} duplicatas ignoradas"
            )
            
        except Exception as e:
            logger.error(f"Erro ao salvar dados: {e}")
            session.rollback()
            saved_count = 0
        finally:
            session.close()
        
        return saved_count
    
    def save_raw_file(self, data: any, filename: str):
        """
        Salva arquivo raw em data/raw/[fonte]/
        
        Args:
            data: Dados a salvar (dict, list, string, etc)
            filename: Nome do arquivo
        """
        # Criar diretório da fonte
        raw_dir = Path(f"data/raw/{self.source_name.lower().replace('/', '_')}")
        raw_dir.mkdir(parents=True, exist_ok=True)
        
        filepath = raw_dir / filename
        
        # Salvar conforme tipo
        if isinstance(data, (dict, list)):
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, default=str, ensure_ascii=False)
        else:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(str(data))
        
        logger.debug(f"Arquivo raw salvo: {filepath}")
    
    def run(self, data_ref: date, save_raw: bool = True, **kwargs) -> int:
        """
        Executa coleta completa: coleta + validação + salvamento
        
        Args:
            data_ref: Data de referência
            save_raw: Se True, salva arquivo raw
            **kwargs: Parâmetros do coletor
            
        Returns:
            Número de registros salvos
        """
        logger.info(f"Iniciando coleta: {self.source_name} - {data_ref}")
        
        try:
            # Coletar dados
            self.collected_data = self.collect(data_ref, **kwargs)
            
            if not self.collected_data:
                logger.warning(f"{self.source_name}: Nenhum dado coletado")
                return 0
            
            # Salvar arquivo raw (opcional)
            if save_raw:
                filename = f"{data_ref.strftime('%Y-%m')}.json"
                self.save_raw_file(self.collected_data, filename)
            
            # Salvar no banco
            saved = self.save_to_database()
            
            logger.success(
                f"Coleta concluída: {self.source_name} - "
                f"{len(self.collected_data)} coletados, {saved} salvos"
            )
            
            return saved
            
        except Exception as e:
            logger.error(f"Erro na coleta {self.source_name}: {e}")
            return 0
```

---

## TAREFA 2: IMPLEMENTAR IBGE_COLLECTOR.PY

**Arquivo:** `src/collectors/ibge_collector.py`

```python
"""
Coletor de dados do IBGE via API SIDRA
"""

from datetime import date
from typing import List, Dict
import sidrapy
import pandas as pd
from retry import retry

from .base_collector import BaseCollector
from src.utils.logger import logger


class IBGECollector(BaseCollector):
    """
    Coletor de dados do IBGE via API SIDRA
    
    Tabelas utilizadas:
    - 1612: Capacidade útil de armazenagem
    - 1846: Produção industrial
    - 6442: Receita de serviços (transporte/armazenagem)
    """
    
    # Códigos das tabelas SIDRA
    TABELA_CAPACIDADE_ARMAZENAGEM = '1612'
    TABELA_PRODUCAO_INDUSTRIAL = '1846'
    TABELA_RECEITA_SERVICOS = '6442'
    
    def __init__(self):
        super().__init__(
            source_name="IBGE/SIDRA",
            source_type="API",
            url_base="https://apisidra.ibge.gov.br/"
        )
    
    @retry(tries=3, delay=2, backoff=2)
    def collect(self, data_ref: date, tabelas: List[str] = None) -> List[Dict]:
        """
        Coleta dados do SIDRA para o período especificado
        
        Args:
            data_ref: Mês/ano de referência
            tabelas: Lista de códigos de tabelas (se None, coleta todas)
        
        Returns:
            Lista de dados brutos
        """
        if tabelas is None:
            tabelas = [
                self.TABELA_CAPACIDADE_ARMAZENAGEM,
                self.TABELA_PRODUCAO_INDUSTRIAL,
                self.TABELA_RECEITA_SERVICOS
            ]
        
        all_data = []
        
        for table_code in tabelas:
            try:
                logger.info(f"Coletando tabela SIDRA {table_code}...")
                data = self._collect_table(table_code, data_ref)
                all_data.extend(data)
                logger.success(f"Tabela {table_code}: {len(data)} registros")
                
            except Exception as e:
                logger.error(f"Erro na tabela {table_code}: {e}")
        
        return all_data
    
    def _collect_table(self, table_code: str, data_ref: date) -> List[Dict]:
        """Coleta uma tabela específica do SIDRA"""
        
        # Configurar período (SIDRA usa formato YYYYMM)
        period = data_ref.strftime('%Y%m')
        
        try:
            # Fazer requisição à API
            df = sidrapy.get_table(
                table_code=table_code,
                territorial_level='1',  # Brasil
                ibge_territorial_code='all',
                period=period
            )
            
            if df is None or df.empty:
                logger.warning(f"Tabela {table_code} retornou vazia")
                return []
            
            # Transformar para formato padrão
            transformed = self._transform_sidra_data(df, table_code, data_ref)
            
            return transformed
            
        except Exception as e:
            logger.error(f"Erro ao coletar tabela {table_code}: {e}")
            return []
    
    def _transform_sidra_data(self, df: pd.DataFrame, table_code: str, 
                              data_ref: date) -> List[Dict]:
        """
        Transforma dados do SIDRA para formato padrão LogiNexo
        """
        transformed = []
        
        # Mapear tabela para tipo de dado e setor
        if table_code == self.TABELA_CAPACIDADE_ARMAZENAGEM:
            tipo_dado = "Capacidade de Armazenagem"
            setor = "Logística"
            
        elif table_code == self.TABELA_PRODUCAO_INDUSTRIAL:
            tipo_dado = "Produção Industrial"
            setor = "Indústria"  # Pode filtrar por subsetor depois
            
        elif table_code == self.TABELA_RECEITA_SERVICOS:
            tipo_dado = "Receita de Serviços Logísticos"
            setor = "Logística"
        else:
            tipo_dado = "Outros"
            setor = "Diversos"
        
        # Processar cada linha do DataFrame
        for idx, row in df.iterrows():
            try:
                # Extrair valor numérico
                valor_str = str(row.get('Valor', row.get('V', '')))
                
                # Limpar e converter valor
                valor_numerico = self._parse_valor(valor_str)
                
                if valor_numerico is None:
                    continue
                
                item = {
                    'data_referencia': data_ref,
                    'tipo_dado': tipo_dado,
                    'setor': setor,
                    'regiao': self._map_regiao(row.get('Território', 'Brasil')),
                    'valor_numerico': valor_numerico,
                    'unidade': row.get('Unidade de Medida', ''),
                    'payload_completo': row.to_dict()
                }
                
                transformed.append(item)
                
            except Exception as e:
                logger.warning(f"Erro ao processar linha {idx}: {e}")
                continue
        
        return transformed
    
    def _parse_valor(self, valor_str: str) -> float:
        """
        Converte string do SIDRA em float
        
        Formatos aceitos:
        - "1.234,56" (formato brasileiro)
        - "1234.56" (formato internacional)
        - "..." (dado não disponível)
        - "-" (dado inexistente)
        """
        if not valor_str or valor_str in ['...', '-', 'X']:
            return None
        
        try:
            # Remover espaços
            clean = valor_str.strip()
            
            # Se tem vírgula, é formato brasileiro
            if ',' in clean:
                clean = clean.replace('.', '').replace(',', '.')
            
            return float(clean)
            
        except (ValueError, AttributeError):
            logger.warning(f"Não foi possível converter valor: {valor_str}")
            return None
    
    def _map_regiao(self, territorio: str) -> str:
        """Mapeia território do IBGE para regiões do LogiNexo"""
        
        mapping = {
            'Brasil': 'Nacional',
            'São Paulo': 'Grande São Paulo',
            'ABC Paulista': 'ABC Paulista',
            'Região Metropolitana de São Paulo': 'Grande São Paulo',
            'Guarulhos': 'Guarulhos',
        }
        
        # Procurar match exato
        if territorio in mapping:
            return mapping[territorio]
        
        # Procurar match parcial
        for key, value in mapping.items():
            if key.lower() in territorio.lower():
                return value
        
        # Default
        return 'Nacional'
```

---

## TAREFA 3: IMPLEMENTAR B3_COLLECTOR.PY

**Arquivo:** `src/collectors/b3_collector.py`

```python
"""
Scraper de balanços corporativos da B3 (Bolsa de Valores)
"""

from datetime import date
from typing import List, Dict
import requests
from bs4 import BeautifulSoup
import time
import re

from .base_collector import BaseCollector
from src.utils.logger import logger


class B3Collector(BaseCollector):
    """
    Scraper de balanços corporativos da B3
    
    Foca em dados de estoque/inventário de empresas listadas
    para calcular giro de estoque (CMV / Estoque Médio)
    """
    
    # Base URL da área de RI da B3
    BASE_URL = "https://www.rad.cvm.gov.br"
    
    # Empresas prioritárias
    EMPRESAS_AUTOMOTIVO = {
        'PCAR3': 'Cia Hering',
        'RAPT4': 'Raia Drogasil',
        'LREN3': 'Lojas Renner'
    }
    
    EMPRESAS_CONSUMO = {
        'ABEV3': 'Ambev',
        'JBSS3': 'JBS',
        'BRFS3': 'BRF'
    }
    
    def __init__(self):
        super().__init__(
            source_name="B3 Balanços",
            source_type="Scraper",
            url_base=self.BASE_URL
        )
        
        # Session para manter cookies
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'
        })
    
    def collect(self, data_ref: date, empresas: Dict[str, str] = None) -> List[Dict]:
        """
        Coleta dados de balanços das empresas especificadas
        
        Args:
            data_ref: Trimestre de referência
            empresas: Dict {ticker: nome} (se None, usa lista padrão)
        
        Returns:
            Lista de dados brutos
        """
        if empresas is None:
            empresas = {**self.EMPRESAS_AUTOMOTIVO, **self.EMPRESAS_CONSUMO}
        
        all_data = []
        
        for ticker, nome in empresas.items():
            try:
                logger.info(f"Coletando dados de {nome} ({ticker})...")
                
                data = self._scrape_empresa(ticker, nome, data_ref)
                
                if data:
                    all_data.extend(data)
                    logger.success(f"{ticker}: {len(data)} registros")
                else:
                    logger.warning(f"{ticker}: Sem dados disponíveis")
                
                # Rate limiting (respeitar servidor)
                time.sleep(2)
                
            except Exception as e:
                logger.error(f"Erro em {ticker}: {e}")
        
        return all_data
    
    def _scrape_empresa(self, ticker: str, nome: str, data_ref: date) -> List[Dict]:
        """
        Scrape dados de uma empresa específica
        
        NOTA: Esta é uma implementação SIMPLIFICADA.
        Para produção, seria necessário:
        1. Autenticação no site da CVM
        2. Download de DFPs/ITRs
        3. Parse de XMLs/PDFs
        
        Por ora, vamos simular com dados de exemplo.
        """
        
        # IMPLEMENTAÇÃO SIMPLIFICADA - DADOS SIMULADOS
        # Na versão real, faria scraping do site da CVM/B3
        
        logger.warning(
            f"B3Collector: Implementação simplificada para {ticker}. "
            "Gerando dados simulados baseados em padrões setoriais."
        )
        
        # Determinar setor
        setor = self._classify_sector(ticker)
        
        # Gerar dados simulados realistas
        # (Na produção, viria do scraping real)
        dados_simulados = self._generate_sample_data(ticker, nome, setor, data_ref)
        
        return dados_simulados
    
    def _generate_sample_data(self, ticker: str, nome: str, 
                              setor: str, data_ref: date) -> List[Dict]:
        """
        Gera dados simulados realistas baseados em benchmarks setoriais
        
        TODO: Substituir por scraping real dos balanços
        """
        
        # Benchmarks aproximados por setor (baseados em médias históricas)
        benchmarks = {
            'Automotivo': {
                'estoque_medio_milhoes': 500,
                'cmv_milhoes': 2000,
                'giro_estimado': 4.0
            },
            'Consumo': {
                'estoque_medio_milhoes': 800,
                'cmv_milhoes': 4000,
                'giro_estimado': 5.0
            }
        }
        
        bench = benchmarks.get(setor, benchmarks['Consumo'])
        
        data = [{
            'data_referencia': data_ref,
            'tipo_dado': 'Estoque Médio (Balanço)',
            'setor': setor,
            'regiao': 'Nacional',
            'valor_numerico': bench['estoque_medio_milhoes'],
            'unidade': 'R$ milhões',
            'payload_completo': {
                'ticker': ticker,
                'empresa': nome,
                'estoque_medio': bench['estoque_medio_milhoes'],
                'cmv': bench['cmv_milhoes'],
                'giro_calculado': bench['giro_estimado'],
                'fonte': 'Dados simulados - benchmarks setoriais',
                'observacao': 'Substituir por scraping real em produção'
            }
        }]
        
        return data
    
    def _classify_sector(self, ticker: str) -> str:
        """Classifica empresa em setor"""
        if ticker in self.EMPRESAS_AUTOMOTIVO:
            return 'Automotivo'
        elif ticker in self.EMPRESAS_CONSUMO:
            return 'Consumo'
        return 'Outros'
```

---

## TAREFA 4: IMPLEMENTAR FGV_COLLECTOR.PY

**Arquivo:** `src/collectors/fgv_collector.py`

```python
"""
Coletor de dados da FGV/IBRE (índices econômicos)
"""

from datetime import date
from typing import List, Dict
import requests
import pandas as pd

from .base_collector import BaseCollector
from src.utils.logger import logger


class FGVCollector(BaseCollector):
    """
    Coletor de índices econômicos da FGV/IBRE
    
    Foca em:
    - IPA (Índice de Preços ao Produtor Amplo)
    - Sondagem da Indústria
    - Custos logísticos
    """
    
    # URL da API de dados FGV
    API_URL = "https://portalibre.fgv.br/api"
    
    def __init__(self):
        super().__init__(
            source_name="FGV/IBRE",
            source_type="API",
            url_base=self.API_URL
        )
    
    def collect(self, data_ref: date, series: List[str] = None) -> List[Dict]:
        """
        Coleta séries temporais da FGV
        
        Args:
            data_ref: Mês/ano de referência
            series: Lista de códigos de séries (se None, coleta principais)
        
        Returns:
            Lista de dados brutos
        """
        
        # IMPLEMENTAÇÃO SIMPLIFICADA
        # A API real da FGV requer autenticação e tem estrutura complexa
        
        logger.warning(
            "FGVCollector: Implementação simplificada. "
            "Gerando dados simulados de índices econômicos."
        )
        
        all_data = []
        
        # Séries principais
        indices = {
            'IPA-DI': 'Índice de Preços ao Produtor',
            'IC-BR': 'Índice de Confiança Empresarial',
            'NUCI': 'Nível de Utilização da Capacidade Instalada'
        }
        
        for codigo, descricao in indices.items():
            data = self._collect_serie(codigo, descricao, data_ref)
            all_data.extend(data)
        
        return all_data
    
    def _collect_serie(self, codigo: str, descricao: str, 
                       data_ref: date) -> List[Dict]:
        """
        Coleta uma série específica
        
        TODO: Implementar chamada real à API FGV
        """
        
        # Dados simulados realistas
        valores_base = {
            'IPA-DI': 105.5,  # Índice base 100
            'IC-BR': 98.2,
            'NUCI': 82.3  # Percentual
        }
        
        valor = valores_base.get(codigo, 100.0)
        
        return [{
            'data_referencia': data_ref,
            'tipo_dado': descricao,
            'setor': 'Economia',
            'regiao': 'Nacional',
            'valor_numerico': valor,
            'unidade': 'Índice' if 'Índice' in descricao else '%',
            'payload_completo': {
                'codigo_serie': codigo,
                'descricao': descricao,
                'valor': valor,
                'fonte': 'Dados simulados FGV',
                'observacao': 'Implementar API real'
            }
        }]
```

---

## TAREFA 5: IMPLEMENTAR CNI_SCRAPER.PY

**Arquivo:** `src/collectors/custom_scrapers/cni_scraper.py`

```python
"""
Scraper da CNI (Confederação Nacional da Indústria)
"""

from datetime import date
from typing import List, Dict
import requests
from bs4 import BeautifulSoup

from ..base_collector import BaseCollector
from src.utils.logger import logger


class CNIScraper(BaseCollector):
    """
    Scraper de pesquisas e indicadores da CNI
    
    Foca em:
    - Sondagem Industrial
    - Indicadores de Desempenho Industrial
    - Utilização de Capacidade
    """
    
    BASE_URL = "https://www.portaldaindustria.com.br/cni/"
    
    def __init__(self):
        super().__init__(
            source_name="CNI",
            source_type="Scraper",
            url_base=self.BASE_URL
        )
    
    def collect(self, data_ref: date, **kwargs) -> List[Dict]:
        """
        Coleta dados de pesquisas CNI
        
        Args:
            data_ref: Mês/ano de referência
        
        Returns:
            Lista de dados brutos
        """
        
        logger.warning(
            "CNIScraper: Implementação simplificada. "
            "Gerando dados simulados de sondagem industrial."
        )
        
        # Dados simulados baseados em padrões históricos
        dados = [
            {
                'data_referencia': data_ref,
                'tipo_dado': 'Nível de Utilização da Capacidade Instalada',
                'setor': 'Indústria',
                'regiao': 'Nacional',
                'valor_numerico': 78.5,
                'unidade': '%',
                'payload_completo': {
                    'indicador': 'NUCI',
                    'descricao': 'Utilização da capacidade instalada',
                    'valor': 78.5,
                    'fonte': 'CNI - Sondagem Industrial',
                    'observacao': 'Dados simulados'
                }
            },
            {
                'data_referencia': data_ref,
                'tipo_dado': 'Índice de Evolução do Emprego',
                'setor': 'Indústria',
                'regiao': 'Nacional',
                'valor_numerico': 49.2,
                'unidade': 'Índice',
                'payload_completo': {
                    'indicador': 'Emprego',
                    'descricao': 'Evolução do número de empregados',
                    'valor': 49.2,
                    'fonte': 'CNI - Sondagem Industrial',
                    'observacao': 'Valores < 50 indicam queda'
                }
            }
        ]
        
        return dados
```

---

## TAREFA 6: CRIAR SCRIPT DE TESTE

**Arquivo:** `scripts/test_collectors.py`

```python
#!/usr/bin/env python3
"""
Script para testar todos os coletores
"""

import sys
from pathlib import Path
from datetime import date

# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.collectors.ibge_collector import IBGECollector
from src.collectors.b3_collector import B3Collector
from src.collectors.fgv_collector import FGVCollector
from src.collectors.custom_scrapers.cni_scraper import CNIScraper
from src.utils.logger import logger


def test_all_collectors():
    """Testa todos os coletores"""
    
    # Data de referência (mês anterior)
    data_ref = date(2026, 1, 1)
    
    logger.info("="*60)
    logger.info("TESTE DE COLETORES - LogiNexo")
    logger.info("="*60)
    
    # 1. Testar IBGE
    logger.info("\n1. Testando IBGE/SIDRA...")
    ibge = IBGECollector()
    saved_ibge = ibge.run(data_ref)
    
    # 2. Testar B3
    logger.info("\n2. Testando B3 Balanços...")
    b3 = B3Collector()
    saved_b3 = b3.run(data_ref)
    
    # 3. Testar FGV
    logger.info("\n3. Testando FGV/IBRE...")
    fgv = FGVCollector()
    saved_fgv = fgv.run(data_ref)
    
    # 4. Testar CNI
    logger.info("\n4. Testando CNI...")
    cni = CNIScraper()
    saved_cni = cni.run(data_ref)
    
    # Resumo
    logger.info("\n" + "="*60)
    logger.info("RESUMO DA COLETA")
    logger.info("="*60)
    logger.info(f"IBGE/SIDRA: {saved_ibge} registros salvos")
    logger.info(f"B3 Balanços: {saved_b3} registros salvos")
    logger.info(f"FGV/IBRE: {saved_fgv} registros salvos")
    logger.info(f"CNI: {saved_cni} registros salvos")
    logger.info(f"TOTAL: {saved_ibge + saved_b3 + saved_fgv + saved_cni} registros")
    logger.info("="*60)


if __name__ == "__main__":
    test_all_collectors()
```

---

## INSTRUÇÕES DE EXECUÇÃO

**Modo:** Agent-Assisted (me mostre o progresso)

**Sequência de implementação:**

1. ✅ Implementar `base_collector.py` (classe base)
2. ✅ Implementar `ibge_collector.py` (API SIDRA)
3. ✅ Implementar `b3_collector.py` (scraper B3)
4. ✅ Implementar `fgv_collector.py` (FGV)
5. ✅ Implementar `cni_scraper.py` (CNI)
6. ✅ Criar `test_collectors.py`
7. ✅ Executar teste e mostrar resultados

**Após implementar, execute:**

```bash
python scripts/test_collectors.py
```

**Me mostre:**
- Confirmação de que todos arquivos foram criados
- Output do teste (quantos registros foram coletados)
- Possíveis erros ou warnings

---

## OBSERVAÇÕES IMPORTANTES

### Sobre implementações simplificadas

**B3, FGV e CNI** estão com dados **simulados** porque:
- Requer autenticação complexa
- Scraping real é mais elaborado
- Para MVP, dados simulados baseados em benchmarks são suficientes

**IBGE/SIDRA** usa API real e vai coletar dados verdadeiros.

### Próximos passos após este prompt

Após implementar os coletores, o próximo passo será:
- **PROMPT 3:** Implementar processamento (cálculo de KPIs)
- **PROMPT 4:** Implementar geração de relatórios PDF

---

**MODO:** Agent-Assisted  
**LINGUAGEM:** Português BR

**PODE COMEÇAR!** 🚀
