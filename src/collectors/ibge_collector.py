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
        
        # Determinar periodicidade baseada na tabela
        # 1612: Anual (usar ano anterior se corrente não disponível)
        # 1846 e 6442: Mensal
        
        try:
            if table_code == self.TABELA_CAPACIDADE_ARMAZENAGEM:
                # Tentar ano da data de referência
                period = data_ref.strftime('%Y')
                # Se estamos no início do ano, dados do ano anterior podem não existir ainda
                # Então, como fallback, vamos pegar os últimos 3 anos disponíveis ('last': '3')
                # A API do SIDRA aceita 'last': 'N' para pegar os últimos N períodos
                df = sidrapy.get_table(
                    table_code=table_code,
                    territorial_level='1',
                    ibge_territorial_code='all',
                    period='last' # Pegar último disponível
                )
            else:
                # Tabelas mensais
                # Tentar período exato, se falhar, pegar último disponível
                period = data_ref.strftime('%Y%m')
                try:
                     df = sidrapy.get_table(
                        table_code=table_code,
                        territorial_level='1',
                        ibge_territorial_code='all',
                        period=period
                    )
                except Exception:
                     # Se falhar data específica, tenta último disponível
                     logger.warning(f"Data {period} indisponível para tabela {table_code}, tentando último disponível")
                     df = sidrapy.get_table(
                        table_code=table_code,
                        territorial_level='1',
                        ibge_territorial_code='all',
                        period='last'
                    )

            if df is None or df.empty:
                logger.warning(f"Tabela {table_code} retornou vazia")
                return []
            
            # SIDRA retorna cabeçalho na primeira linha
            # Vamos ajustar isso
            header = df.iloc[0]
            df = df[1:]
            df.columns = header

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
