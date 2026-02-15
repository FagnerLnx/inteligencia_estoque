"""
Chart Generator - Geração de gráficos para relatórios
"""

import matplotlib
matplotlib.use('Agg')  # Backend sem GUI
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from typing import List

from src.database.models import Indicador
from src.utils.logger import logger


class ChartGenerator:
    """Gera gráficos para relatórios"""
    
    def __init__(self):
        # Configurar estilo
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (10, 6)
        plt.rcParams['font.size'] = 10
        
        # Diretório para salvar gráficos
        self.charts_dir = Path("outputs/charts")
        self.charts_dir.mkdir(parents=True, exist_ok=True)
    
    def create_giro_chart(self, indicadores: List[Indicador]) -> str:
        """
        Cria gráfico de barras de giro de estoque
        
        Args:
            indicadores: Lista de indicadores
        
        Returns:
            Caminho do arquivo da imagem
        """
        try:
            # Filtrar dados válidos
            data = [(i.setor, i.giro_estoque) for i in indicadores if i.giro_estoque]
            
            if not data:
                logger.warning("Sem dados para gráfico de giro")
                return None
            
            setores, giros = zip(*data)
            
            # Criar gráfico
            fig, ax = plt.subplots()
            colors = sns.color_palette("Blues_r", len(setores))
            
            bars = ax.bar(setores, giros, color=colors)
            
            # Adicionar valores nas barras
            for bar in bars:
                height = bar.get_height()
                ax.text(
                    bar.get_x() + bar.get_width()/2., height,
                    f'{height:.1f}x',
                    ha='center', va='bottom'
                )
            
            ax.set_xlabel('Setor')
            ax.set_ylabel('Giro de Estoque (vezes)')
            ax.set_title('Giro de Estoque por Setor')
            plt.xticks(rotation=45, ha='right')
            plt.tight_layout()
            
            # Salvar
            filepath = self.charts_dir / "giro_estoque.png"
            plt.savefig(filepath, dpi=150, bbox_inches='tight')
            plt.close()
            
            logger.debug(f"Gráfico de giro salvo: {filepath}")
            
            return str(filepath)
            
        except Exception as e:
            logger.error(f"Erro ao criar gráfico de giro: {e}")
            return None
    
    def create_acuracidade_chart(self, indicadores: List[Indicador]) -> str:
        """Cria gráfico de acuracidade"""
        
        try:
            data = [(i.setor, i.acuracidade_media) for i in indicadores if i.acuracidade_media]
            
            if not data:
                return None
            
            setores, acuracidades = zip(*data)
            
            fig, ax = plt.subplots()
            colors = sns.color_palette("Greens_r", len(setores))
            
            bars = ax.bar(setores, acuracidades, color=colors)
            
            for bar in bars:
                height = bar.get_height()
                ax.text(
                    bar.get_x() + bar.get_width()/2., height,
                    f'{height:.1f}%',
                    ha='center', va='bottom'
                )
            
            ax.set_xlabel('Setor')
            ax.set_ylabel('Acuracidade (%)')
            ax.set_title('Acuracidade de Inventário por Setor')
            ax.axhline(y=95, color='r', linestyle='--', label='Meta (95%)')
            ax.legend()
            plt.xticks(rotation=45, ha='right')
            plt.tight_layout()
            
            filepath = self.charts_dir / "acuracidade.png"
            plt.savefig(filepath, dpi=150, bbox_inches='tight')
            plt.close()
            
            return str(filepath)
            
        except Exception as e:
            logger.error(f"Erro ao criar gráfico de acuracidade: {e}")
            return None
