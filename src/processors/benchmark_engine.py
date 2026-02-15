"""
Benchmark Engine - Geração de benchmarks setoriais
"""

import pandas as pd
from datetime import date, timedelta
from typing import Dict, Optional

from src.database.models import get_session, Indicador, Benchmark
from src.utils.logger import logger


class BenchmarkEngine:
    """Gera benchmarks e comparações setoriais"""
    
    def __init__(self):
        self.session = get_session()
    
    def generate_benchmark(self, periodo_inicio: date, periodo_fim: date, 
                          setor: str) -> Dict:
        """
        Gera benchmark agregado para um período
        
        Args:
            periodo_inicio: Data inicial
            periodo_fim: Data final
            setor: Setor para análise
        
        Returns:
            Dict com estatísticas agregadas
        """
        logger.info(f"Gerando benchmark: {setor} ({periodo_inicio} a {periodo_fim})")
        
        # Buscar indicadores do período
        indicadores = self.session.query(Indicador).filter(
            Indicador.setor == setor,
            Indicador.data_referencia >= periodo_inicio,
            Indicador.data_referencia <= periodo_fim
        ).all()
        
        if not indicadores:
            logger.warning(f"Sem indicadores para {setor} no período")
            return None
        
        # Converter para DataFrame
        df = pd.DataFrame([{
            'giro_estoque': i.giro_estoque,
            'acuracidade_media': i.acuracidade_media,
            'taxa_perdas_total': i.taxa_perdas_total,
            'cobertura_dias': i.cobertura_dias
        } for i in indicadores])
        
        # Calcular estatísticas
        benchmark = {
            'periodo_inicio': periodo_inicio,
            'periodo_fim': periodo_fim,
            'setor': setor,
            'regiao': 'Nacional',
            
            # Estatísticas de Giro
            'giro_media': df['giro_estoque'].mean() if 'giro_estoque' in df else None,
            'giro_mediana': df['giro_estoque'].median() if 'giro_estoque' in df else None,
            'giro_percentil_25': df['giro_estoque'].quantile(0.25) if 'giro_estoque' in df else None,
            'giro_percentil_75': df['giro_estoque'].quantile(0.75) if 'giro_estoque' in df else None,
            'giro_percentil_90': df['giro_estoque'].quantile(0.90) if 'giro_estoque' in df else None,
            
            # Estatísticas de Acuracidade
            'acuracidade_media': df['acuracidade_media'].mean() if 'acuracidade_media' in df else None,
            'acuracidade_mediana': df['acuracidade_media'].median() if 'acuracidade_media' in df else None,
            
            # Estatísticas de Perdas
            'perdas_media': df['taxa_perdas_total'].mean() if 'taxa_perdas_total' in df else None,
            'perdas_mediana': df['taxa_perdas_total'].median() if 'taxa_perdas_total' in df else None,
            
            # Tendências
            'tendencia_giro': self._identify_trend(df, 'giro_estoque'),
            'variacao_trimestral_giro': self._calculate_variation(df, 'giro_estoque'),
            
            # Metadados
            'numero_empresas': len(indicadores),
            'confidence_score': self._calculate_confidence(len(indicadores))
        }
        
        logger.success(f"Benchmark gerado: {setor}")
        
        return benchmark
    
    def _identify_trend(self, df: pd.DataFrame, column: str) -> str:
        """Identifica tendência (Alta, Estável, Queda)"""
        if column not in df or df[column].isna().all():
            return 'Estável'
        
        # Se tivermos poucos pontos, retornar estável
        if len(df) < 3:
            return 'Estável'
        
        # Comparar primeira e última metade
        mid = len(df) // 2
        first_half = df[column].iloc[:mid].mean()
        second_half = df[column].iloc[mid:].mean()
        
        if second_half > first_half * 1.05:  # 5% de crescimento
            return 'Alta'
        elif second_half < first_half * 0.95:  # 5% de queda
            return 'Queda'
        else:
            return 'Estável'
    
    def _calculate_variation(self, df: pd.DataFrame, column: str) -> Optional[float]:
        """Calcula variação percentual"""
        if column not in df or len(df) < 2:
            return None
        
        first = df[column].iloc[0]
        last = df[column].iloc[-1]
        
        if first and first != 0:
            return round(((last - first) / first) * 100, 2)
        
        return None
    
    def _calculate_confidence(self, sample_size: int) -> float:
        """Calcula score de confiança (0-1)"""
        # Quanto maior a amostra, maior a confiança
        if sample_size >= 20:
            return 0.95
        elif sample_size >= 10:
            return 0.80
        elif sample_size >= 5:
            return 0.65
        else:
            return 0.50
    
    def save_to_database(self, benchmark: Dict) -> bool:
        """Salva benchmark no banco"""
        try:
            bench = Benchmark(**benchmark)
            self.session.add(bench)
            self.session.commit()
            logger.success("Benchmark salvo no banco")
            return True
        except Exception as e:
            logger.error(f"Erro ao salvar benchmark: {e}")
            self.session.rollback()
            return False
    
    def __del__(self):
        if hasattr(self, 'session'):
            self.session.close()
