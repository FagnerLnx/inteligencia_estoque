"""
Indicator Calculator - Cálculo de KPIs de inventário
"""

import pandas as pd
from datetime import date
from typing import Dict, Optional

from src.database.models import get_session, Indicador
from src.processors.data_cleaner import DataCleaner
from src.utils.logger import logger


class IndicatorCalculator:
    """Calcula indicadores de inventário"""
    
    def __init__(self):
        self.cleaner = DataCleaner()
        self.session = get_session()
    
    def calculate_all(self, data_ref: date, setor: str) -> Dict:
        """
        Calcula todos os indicadores para um setor/período
        
        Args:
            data_ref: Data de referência
            setor: Setor (Automotivo, Consumo, etc)
        
        Returns:
            Dict com todos os indicadores
        """
        logger.info(f"Calculando indicadores: {setor} - {data_ref}")
        
        # Obter dados limpos
        df = self.cleaner.clean_all(data_ref)
        df_setor = df[df['setor'] == setor]
        
        if df_setor.empty:
            logger.warning(f"Sem dados para {setor}")
            return None
        
        # Calcular indicadores
        indicadores = {
            'data_referencia': data_ref,
            'setor': setor,
            'regiao': 'Nacional',  # Default
            
            # Giro de estoque
            'giro_estoque': self._calculate_giro(df_setor),
            'cobertura_dias': self._calculate_cobertura(df_setor),
            
            # Acuracidade (simulado - não temos dados reais ainda)
            'acuracidade_media': self._simulate_acuracidade(setor),
            
            # Perdas (simulado)
            'taxa_perdas_total': self._simulate_perdas(setor),
            
            # Metadados
            'numero_empresas_amostra': len(df_setor),
            'confiabilidade': self._assess_reliability(len(df_setor))
        }
        
        logger.success(f"Indicadores calculados: {setor}")
        
        return indicadores
    
    def _calculate_giro(self, df: pd.DataFrame) -> Optional[float]:
        """
        Calcula giro de estoque
        Fórmula: CMV / Estoque Médio
        """
        # Procurar dados de estoque
        estoque_data = df[df['tipo_dado'].str.contains('Estoque', case=False, na=False)]
        
        if estoque_data.empty:
            logger.debug("Sem dados de estoque para calcular giro")
            return None
        
        # Extrair giro do payload (dados B3 já têm isso calculado)
        giros = []
        for _, row in estoque_data.iterrows():
            # Tentar extrair do payload_completo se disponível
            # Por enquanto, usar valor médio setorial
            pass
        
        # Como não temos CMV real, usar benchmark por setor
        return self._get_benchmark_giro(df['setor'].iloc[0] if not df.empty else 'Consumo')
    
    def _get_benchmark_giro(self, setor: str) -> float:
        """Retorna giro de estoque benchmark por setor"""
        benchmarks = {
            'Automotivo': 4.0,
            'Consumo': 5.0,
            'Indústria': 3.5,
            'Logística': 6.0
        }
        return benchmarks.get(setor, 4.5)
    
    def _calculate_cobertura(self, df: pd.DataFrame) -> float:
        """
        Calcula cobertura de estoque em dias
        Fórmula: (Estoque Atual / Demanda Média Diária)
        """
        # Aproximação: 365 / Giro
        giro = self._calculate_giro(df)
        if giro and giro > 0:
            return round(365 / giro, 1)
        return None
    
    def _simulate_acuracidade(self, setor: str) -> float:
        """
        Simula acuracidade média por setor
        (Dados reais viriam de auditorias/inventários)
        """
        benchmarks = {
            'Automotivo': 96.5,
            'Consumo': 94.8,
            'Indústria': 95.2,
            'Logística': 97.0
        }
        return benchmarks.get(setor, 95.5)
    
    def _simulate_perdas(self, setor: str) -> float:
        """
        Simula taxa de perdas por setor
        (Dados reais viriam de balanços/relatórios)
        """
        benchmarks = {
            'Automotivo': 1.8,  # % do estoque
            'Consumo': 2.5,
            'Indústria': 1.5,
            'Logística': 0.8
        }
        return benchmarks.get(setor, 2.0)
    
    def _assess_reliability(self, sample_size: int) -> str:
        """Avalia confiabilidade baseada no tamanho da amostra"""
        if sample_size >= 10:
            return 'Alta'
        elif sample_size >= 5:
            return 'Média'
        else:
            return 'Baixa'
    
    def save_to_database(self, indicadores: Dict) -> bool:
        """Salva indicadores no banco"""
        try:
            indicador = Indicador(**indicadores)
            self.session.add(indicador)
            self.session.commit()
            logger.success("Indicadores salvos no banco")
            return True
        except Exception as e:
            logger.error(f"Erro ao salvar indicadores: {e}")
            self.session.rollback()
            return False
    
    def __del__(self):
        if hasattr(self, 'session'):
            self.session.close()
