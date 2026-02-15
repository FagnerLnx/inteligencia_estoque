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
