"""
Data Cleaner - Limpeza e padronização de dados
"""

from typing import List, Dict
import pandas as pd
import numpy as np
from datetime import date

from src.database.models import get_session, DadoBruto
from src.utils.logger import logger


class DataCleaner:
    """Limpa e padroniza dados brutos"""
    
    def __init__(self):
        self.session = get_session()
    
    def clean_all(self, data_ref: date = None) -> pd.DataFrame:
        """
        Limpa todos os dados brutos
        
        Args:
            data_ref: Data de referência (se None, pega todos)
        
        Returns:
            DataFrame limpo e padronizado
        """
        logger.info("Iniciando limpeza de dados...")
        
        # Buscar dados do banco
        query = self.session.query(DadoBruto)
        if data_ref:
            query = query.filter(DadoBruto.data_referencia == data_ref)
        
        dados = query.all()
        
        if not dados:
            logger.warning("Nenhum dado para limpar")
            return pd.DataFrame()
        
        # Converter para DataFrame
        df = self._to_dataframe(dados)
        logger.info(f"Dados carregados: {len(df)} registros")
        
        # Pipeline de limpeza
        df = self._remove_duplicates(df)
        df = self._handle_missing_values(df)
        df = self._remove_outliers(df)
        df = self._normalize_units(df)
        
        logger.success(f"Limpeza concluída: {len(df)} registros válidos")
        
        return df
    
    def _to_dataframe(self, dados: List[DadoBruto]) -> pd.DataFrame:
        """Converte lista de DadoBruto para DataFrame"""
        records = []
        for dado in dados:
            records.append({
                'id': dado.id,
                'fonte_id': dado.fonte_id,
                'data_referencia': dado.data_referencia,
                'tipo_dado': dado.tipo_dado,
                'setor': dado.setor,
                'regiao': dado.regiao,
                'valor_numerico': dado.valor_numerico,
                'unidade': dado.unidade,
                'status': dado.status
            })
        return pd.DataFrame(records)
    
    def _remove_duplicates(self, df: pd.DataFrame) -> pd.DataFrame:
        """Remove duplicatas"""
        before = len(df)
        
        # Duplicatas exatas (mesmo valor, setor, tipo, data)
        df = df.drop_duplicates(
            subset=['tipo_dado', 'setor', 'regiao', 'data_referencia', 'valor_numerico'],
            keep='first'
        )
        
        after = len(df)
        removed = before - after
        
        if removed > 0:
            logger.info(f"Duplicatas removidas: {removed}")
        
        return df
    
    def _handle_missing_values(self, df: pd.DataFrame) -> pd.DataFrame:
        """Trata valores faltantes"""
        before = len(df)
        
        # Remover registros sem valor numérico
        df = df[df['valor_numerico'].notna()]
        
        # Remover valores zero ou negativos (quando não fazem sentido)
        df = df[df['valor_numerico'] > 0]
        
        after = len(df)
        removed = before - after
        
        if removed > 0:
            logger.info(f"Valores inválidos removidos: {removed}")
        
        return df
    
    def _remove_outliers(self, df: pd.DataFrame) -> pd.DataFrame:
        """Remove outliers usando IQR method"""
        before = len(df)
        
        # Agrupar por tipo_dado (cada indicador tem sua escala)
        df_clean = pd.DataFrame()
        
        for tipo_dado in df['tipo_dado'].unique():
            subset = df[df['tipo_dado'] == tipo_dado].copy()
            
            if len(subset) < 4:  # Precisa de pelo menos 4 pontos
                df_clean = pd.concat([df_clean, subset])
                continue
            
            # Calcular IQR
            Q1 = subset['valor_numerico'].quantile(0.25)
            Q3 = subset['valor_numerico'].quantile(0.75)
            IQR = Q3 - Q1
            
            # Limites
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            
            # Filtrar
            subset_clean = subset[
                (subset['valor_numerico'] >= lower_bound) & 
                (subset['valor_numerico'] <= upper_bound)
            ]
            
            df_clean = pd.concat([df_clean, subset_clean])
        
        after = len(df_clean)
        removed = before - after
        
        if removed > 0:
            logger.info(f"Outliers removidos: {removed}")
        
        return df_clean.reset_index(drop=True)
    
    def _normalize_units(self, df: pd.DataFrame) -> pd.DataFrame:
        """Normaliza unidades de medida"""
        
        # Mapeamento de unidades equivalentes
        unit_mapping = {
            'hectares': 'Hectares',
            'ha': 'Hectares',
            'r$ milhões': 'R$ milhões',
            'r$ milhoes': 'R$ milhões',
            '%': '%',
            'percentual': '%',
            'indice': 'Índice',
            'índice': 'Índice'
        }
        
        df['unidade'] = df['unidade'].str.lower().str.strip()
        df['unidade'] = df['unidade'].replace(unit_mapping)
        
        logger.debug("Unidades normalizadas")
        
        return df
    
    def get_clean_data_by_sector(self, setor: str) -> pd.DataFrame:
        """Retorna dados limpos de um setor específico"""
        df = self.clean_all()
        return df[df['setor'] == setor]
    
    def __del__(self):
        """Fecha sessão ao destruir objeto"""
        if hasattr(self, 'session'):
            self.session.close()
