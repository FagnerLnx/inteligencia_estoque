# PROMPT 5: GERAÇÃO DE RELATÓRIOS PDF PROFISSIONAIS

## CONTEXTO

Você está **finalizando** o sistema **LogiNexo - Monitor de Inventário** com a última funcionalidade crítica: **geração de relatórios em PDF**.

**Status do projeto:**
✅ Coletores operacionais
✅ Processamento funcionando  
✅ Dashboard Streamlit ativo
⏳ Geração de PDF (esta etapa)

**Workspace:** `/home/casa/inteligencia_estoque`

---

## OBJETIVO

Criar sistema de geração de relatórios PDF profissionais com:
1. **Capa** - Logo LogiNexo + data
2. **Resumo Executivo** - 3-5 insights principais
3. **Seção Giro de Estoque** - Gráficos + análise
4. **Seção Acuracidade** - Comparações setoriais
5. **Seção Perdas** - Breakdown detalhado
6. **Tendências** - Análise temporal
7. **Recomendações** - Ações sugeridas

---

## TAREFA 1: IMPLEMENTAR PDF_GENERATOR.PY

**Arquivo:** `src/generators/pdf_generator.py`

```python
"""
PDF Generator - Geração de relatórios em PDF
"""

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, Image
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from datetime import date, datetime
from pathlib import Path
import io

from src.database.models import get_session, Indicador, Benchmark
from src.generators.chart_generator import ChartGenerator
from src.utils.logger import logger


class PDFGenerator:
    """Gera relatórios em PDF profissionais"""
    
    def __init__(self, mes_referencia: date):
        self.mes_referencia = mes_referencia
        self.session = get_session()
        self.chart_gen = ChartGenerator()
        
        # Configurar estilos
        self.styles = getSampleStyleSheet()
        self._create_custom_styles()
        
        # Story (conteúdo do PDF)
        self.story = []
    
    def _create_custom_styles(self):
        """Cria estilos customizados"""
        
        # Título principal
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1f77b4'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))
        
        # Subtítulo
        self.styles.add(ParagraphStyle(
            name='CustomSubtitle',
            parent=self.styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#666666'),
            spaceAfter=20,
            alignment=TA_CENTER
        ))
        
        # Seção
        self.styles.add(ParagraphStyle(
            name='SectionHeader',
            parent=self.styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#1f77b4'),
            spaceAfter=12,
            spaceBefore=20,
            fontName='Helvetica-Bold'
        ))
        
        # Corpo do texto
        self.styles.add(ParagraphStyle(
            name='CustomBody',
            parent=self.styles['BodyText'],
            fontSize=10,
            alignment=TA_JUSTIFY,
            spaceAfter=12
        ))
        
        # Insight box
        self.styles.add(ParagraphStyle(
            name='InsightBox',
            parent=self.styles['BodyText'],
            fontSize=10,
            textColor=colors.HexColor('#0066cc'),
            leftIndent=20,
            spaceAfter=10
        ))
    
    def generate_report(self, output_path: str = None) -> str:
        """
        Gera relatório completo em PDF
        
        Args:
            output_path: Caminho do arquivo (se None, usa padrão)
        
        Returns:
            Caminho do arquivo gerado
        """
        logger.info(f"Gerando relatório PDF: {self.mes_referencia}")
        
        # Definir caminho de saída
        if not output_path:
            mes_str = self.mes_referencia.strftime('%Y-%m')
            output_dir = Path(f"outputs/{mes_str}")
            output_dir.mkdir(parents=True, exist_ok=True)
            output_path = output_dir / f"LogiNexo_Relatorio_{mes_str}.pdf"
        
        # Criar documento
        doc = SimpleDocTemplate(
            str(output_path),
            pagesize=A4,
            rightMargin=2*cm,
            leftMargin=2*cm,
            topMargin=2*cm,
            bottomMargin=2*cm
        )
        
        # Construir conteúdo
        self._build_cover()
        self._build_executive_summary()
        self._build_giro_section()
        self._build_acuracidade_section()
        self._build_perdas_section()
        self._build_tendencias_section()
        self._build_recomendacoes()
        
        # Gerar PDF
        doc.build(self.story)
        
        logger.success(f"Relatório gerado: {output_path}")
        
        return str(output_path)
    
    def _build_cover(self):
        """Constrói capa do relatório"""
        
        # Espaço inicial
        self.story.append(Spacer(1, 3*cm))
        
        # Título
        title = Paragraph(
            "LogiNexo - Monitor de Inventário",
            self.styles['CustomTitle']
        )
        self.story.append(title)
        
        # Subtítulo
        mes_nome = self.mes_referencia.strftime('%B de %Y')
        mes_nome_pt = {
            'January': 'Janeiro', 'February': 'Fevereiro', 'March': 'Março',
            'April': 'Abril', 'May': 'Maio', 'June': 'Junho',
            'July': 'Julho', 'August': 'Agosto', 'September': 'Setembro',
            'October': 'Outubro', 'November': 'Novembro', 'December': 'Dezembro'
        }
        for en, pt in mes_nome_pt.items():
            mes_nome = mes_nome.replace(en, pt)
        
        subtitle = Paragraph(
            f"Relatório Mensal - {mes_nome}",
            self.styles['CustomSubtitle']
        )
        self.story.append(subtitle)
        
        # Tagline
        self.story.append(Spacer(1, 1*cm))
        tagline = Paragraph(
            "<i>Conectando Dados a Decisões Logísticas</i>",
            self.styles['CustomSubtitle']
        )
        self.story.append(tagline)
        
        # Data de geração
        self.story.append(Spacer(1, 5*cm))
        data_geracao = Paragraph(
            f"Gerado em: {datetime.now().strftime('%d/%m/%Y às %H:%M')}",
            self.styles['Normal']
        )
        self.story.append(data_geracao)
        
        # Quebra de página
        self.story.append(PageBreak())
    
    def _build_executive_summary(self):
        """Constrói resumo executivo"""
        
        # Título da seção
        header = Paragraph("Resumo Executivo", self.styles['SectionHeader'])
        self.story.append(header)
        
        # Buscar dados
        indicadores = self.session.query(Indicador).filter(
            Indicador.data_referencia == self.mes_referencia
        ).all()
        
        if not indicadores:
            self.story.append(Paragraph(
                "Nenhum dado disponível para este período.",
                self.styles['CustomBody']
            ))
            self.story.append(PageBreak())
            return
        
        # Insights principais
        insights = self._generate_insights(indicadores)
        
        intro = Paragraph(
            "Este relatório apresenta uma análise abrangente dos indicadores de "
            "inventário baseada em dados públicos de fontes como IBGE, B3, FGV e CNI. "
            "Abaixo, destacamos os principais insights do período:",
            self.styles['CustomBody']
        )
        self.story.append(intro)
        self.story.append(Spacer(1, 0.5*cm))
        
        # Lista de insights
        for i, insight in enumerate(insights, 1):
            bullet = Paragraph(
                f"• <b>Insight {i}:</b> {insight}",
                self.styles['InsightBox']
            )
            self.story.append(bullet)
        
        self.story.append(PageBreak())
    
    def _generate_insights(self, indicadores) -> list:
        """Gera insights automáticos baseados nos dados"""
        
        insights = []
        
        # Insight 1: Giro médio
        giros = [i.giro_estoque for i in indicadores if i.giro_estoque]
        if giros:
            giro_medio = sum(giros) / len(giros)
            insights.append(
                f"O giro de estoque médio foi de {giro_medio:.1f}x, "
                f"indicando {'alta' if giro_medio > 5 else 'moderada'} rotatividade."
            )
        
        # Insight 2: Acuracidade
        acuracidades = [i.acuracidade_media for i in indicadores if i.acuracidade_media]
        if acuracidades:
            acur_media = sum(acuracidades) / len(acuracidades)
            insights.append(
                f"A acuracidade média de inventário atingiu {acur_media:.1f}%, "
                f"{'superando' if acur_media > 95 else 'próximo de'} o benchmark de excelência (95%)."
            )
        
        # Insight 3: Perdas
        perdas = [i.taxa_perdas_total for i in indicadores if i.taxa_perdas_total]
        if perdas:
            perda_media = sum(perdas) / len(perdas)
            insights.append(
                f"As perdas médias ficaram em {perda_media:.1f}% do estoque, "
                f"{'dentro' if perda_media < 2.5 else 'acima'} da média setorial."
            )
        
        # Insight 4: Setores analisados
        setores = set(i.setor for i in indicadores)
        insights.append(
            f"Análise contemplou {len(setores)} setores: {', '.join(setores)}."
        )
        
        # Insight 5: Recomendação
        if giros and giro_medio < 4:
            insights.append(
                "Recomenda-se revisar políticas de reposição para melhorar o giro de estoque."
            )
        elif acuracidades and acur_media < 95:
            insights.append(
                "Sugere-se investir em sistemas de gestão (WMS) para melhorar a acuracidade."
            )
        else:
            insights.append(
                "Os indicadores demonstram gestão eficiente do inventário no período."
            )
        
        return insights[:5]  # Máximo 5 insights
    
    def _build_giro_section(self):
        """Constrói seção de giro de estoque"""
        
        header = Paragraph("Giro de Estoque Setorial", self.styles['SectionHeader'])
        self.story.append(header)
        
        intro = Paragraph(
            "O giro de estoque mede quantas vezes o inventário é renovado no período. "
            "Quanto maior o giro, mais eficiente é a gestão do estoque.",
            self.styles['CustomBody']
        )
        self.story.append(intro)
        self.story.append(Spacer(1, 0.5*cm))
        
        # Buscar dados
        indicadores = self.session.query(Indicador).filter(
            Indicador.data_referencia == self.mes_referencia
        ).all()
        
        # Criar tabela
        data = [['Setor', 'Giro (vezes)', 'Cobertura (dias)', 'Confiabilidade']]
        
        for ind in indicadores:
            if ind.giro_estoque:
                data.append([
                    ind.setor,
                    f"{ind.giro_estoque:.1f}x",
                    f"{ind.cobertura_dias:.0f}" if ind.cobertura_dias else "N/A",
                    ind.confiabilidade or "N/A"
                ])
        
        if len(data) > 1:
            table = Table(data, colWidths=[4*cm, 3*cm, 3*cm, 3*cm])
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f77b4')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            self.story.append(table)
        else:
            self.story.append(Paragraph("Sem dados disponíveis.", self.styles['CustomBody']))
        
        # Gráfico (se houver)
        chart_path = self.chart_gen.create_giro_chart(indicadores)
        if chart_path and Path(chart_path).exists():
            self.story.append(Spacer(1, 0.5*cm))
            img = Image(chart_path, width=15*cm, height=10*cm)
            self.story.append(img)
        
        self.story.append(PageBreak())
    
    def _build_acuracidade_section(self):
        """Constrói seção de acuracidade"""
        
        header = Paragraph("Acuracidade de Inventário", self.styles['SectionHeader'])
        self.story.append(header)
        
        intro = Paragraph(
            "A acuracidade mede a precisão entre o estoque físico e o sistêmico. "
            "Empresas de classe mundial atingem >98% de acuracidade.",
            self.styles['CustomBody']
        )
        self.story.append(intro)
        self.story.append(Spacer(1, 0.5*cm))
        
        # Buscar dados
        indicadores = self.session.query(Indicador).filter(
            Indicador.data_referencia == self.mes_referencia
        ).all()
        
        # Criar tabela
        data = [['Setor', 'Acuracidade (%)', 'Status']]
        
        for ind in indicadores:
            if ind.acuracidade_media:
                status = "Excelente" if ind.acuracidade_media >= 98 else \
                         "Bom" if ind.acuracidade_media >= 95 else "Regular"
                
                data.append([
                    ind.setor,
                    f"{ind.acuracidade_media:.1f}%",
                    status
                ])
        
        if len(data) > 1:
            table = Table(data, colWidths=[5*cm, 4*cm, 4*cm])
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#28a745')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.lightgreen),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            self.story.append(table)
        
        self.story.append(PageBreak())
    
    def _build_perdas_section(self):
        """Constrói seção de perdas"""
        
        header = Paragraph("Perdas e Obsolescência", self.styles['SectionHeader'])
        self.story.append(header)
        
        intro = Paragraph(
            "As perdas de estoque impactam diretamente a rentabilidade. "
            "A média setorial varia entre 1-3% do valor total do estoque.",
            self.styles['CustomBody']
        )
        self.story.append(intro)
        self.story.append(Spacer(1, 0.5*cm))
        
        # Buscar dados
        indicadores = self.session.query(Indicador).filter(
            Indicador.data_referencia == self.mes_referencia
        ).all()
        
        # Criar tabela
        data = [['Setor', 'Perdas Totais (%)', 'Status']]
        
        for ind in indicadores:
            if ind.taxa_perdas_total:
                status = "Ótimo" if ind.taxa_perdas_total < 1.5 else \
                         "Bom" if ind.taxa_perdas_total < 2.5 else "Alto"
                
                data.append([
                    ind.setor,
                    f"{ind.taxa_perdas_total:.1f}%",
                    status
                ])
        
        if len(data) > 1:
            table = Table(data, colWidths=[5*cm, 4*cm, 4*cm])
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#dc3545')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.lavender),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            self.story.append(table)
        
        self.story.append(PageBreak())
    
    def _build_tendencias_section(self):
        """Constrói seção de tendências"""
        
        header = Paragraph("Análise de Tendências", self.styles['SectionHeader'])
        self.story.append(header)
        
        # Buscar benchmarks
        benchmarks = self.session.query(Benchmark).filter(
            Benchmark.periodo_fim == self.mes_referencia
        ).all()
        
        if not benchmarks:
            self.story.append(Paragraph("Sem dados de tendências disponíveis.", self.styles['CustomBody']))
            self.story.append(PageBreak())
            return
        
        intro = Paragraph(
            "A análise de tendências identifica movimentos de alta, estabilidade ou queda "
            "nos indicadores ao longo do tempo.",
            self.styles['CustomBody']
        )
        self.story.append(intro)
        self.story.append(Spacer(1, 0.5*cm))
        
        # Criar tabela
        data = [['Setor', 'Tendência', 'Variação (%)', 'Confiança']]
        
        for bench in benchmarks:
            data.append([
                bench.setor,
                bench.tendencia_giro or "Estável",
                f"{bench.variacao_trimestral_giro:+.1f}%" if bench.variacao_trimestral_giro else "N/A",
                f"{bench.confidence_score:.0%}" if bench.confidence_score else "N/A"
            ])
        
        table = Table(data, colWidths=[4*cm, 3*cm, 3*cm, 3*cm])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#6c757d')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.lightgrey),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        self.story.append(table)
        self.story.append(PageBreak())
    
    def _build_recomendacoes(self):
        """Constrói seção de recomendações"""
        
        header = Paragraph("Recomendações", self.styles['SectionHeader'])
        self.story.append(header)
        
        intro = Paragraph(
            "Com base na análise dos indicadores, recomendamos as seguintes ações:",
            self.styles['CustomBody']
        )
        self.story.append(intro)
        self.story.append(Spacer(1, 0.5*cm))
        
        # Gerar recomendações baseadas nos dados
        recomendacoes = self._generate_recomendacoes()
        
        for i, rec in enumerate(recomendacoes, 1):
            bullet = Paragraph(
                f"{i}. {rec}",
                self.styles['CustomBody']
            )
            self.story.append(bullet)
            self.story.append(Spacer(1, 0.3*cm))
    
    def _generate_recomendacoes(self) -> list:
        """Gera recomendações automáticas"""
        
        recomendacoes = []
        
        # Buscar indicadores
        indicadores = self.session.query(Indicador).filter(
            Indicador.data_referencia == self.mes_referencia
        ).all()
        
        if not indicadores:
            return ["Coletar mais dados para gerar recomendações personalizadas."]
        
        # Análise de giro
        giros = [i.giro_estoque for i in indicadores if i.giro_estoque]
        if giros:
            giro_medio = sum(giros) / len(giros)
            if giro_medio < 4:
                recomendacoes.append(
                    "Revisar políticas de reposição de estoque para melhorar o giro. "
                    "Considerar implementar Just-in-Time (JIT) para itens de alto volume."
                )
        
        # Análise de acuracidade
        acuracidades = [i.acuracidade_media for i in indicadores if i.acuracidade_media]
        if acuracidades:
            acur_media = sum(acuracidades) / len(acuracidades)
            if acur_media < 95:
                recomendacoes.append(
                    "Investir em sistema WMS para melhorar a acuracidade de inventário. "
                    "Meta: atingir >98% nos próximos 6 meses."
                )
        
        # Análise de perdas
        perdas = [i.taxa_perdas_total for i in indicadores if i.taxa_perdas_total]
        if perdas:
            perda_media = sum(perdas) / len(perdas)
            if perda_media > 2:
                recomendacoes.append(
                    "Implementar auditoria de perdas para identificar causas raíz. "
                    "Focar em prevenção de obsolescência através de melhor previsão de demanda."
                )
        
        # Recomendação padrão
        if len(recomendacoes) < 3:
            recomendacoes.append(
                "Manter monitoramento contínuo dos KPIs de inventário através do LogiNexo."
            )
        
        return recomendacoes
    
    def __del__(self):
        """Fecha sessão"""
        if hasattr(self, 'session'):
            self.session.close()
```

---

## TAREFA 2: IMPLEMENTAR CHART_GENERATOR.PY

**Arquivo:** `src/generators/chart_generator.py`

```python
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
```

---

## TAREFA 3: CRIAR SCRIPT DE TESTE

**Arquivo:** `scripts/generate_pdf_report.py`

```python
#!/usr/bin/env python3
"""
Script para gerar relatório PDF
"""

import sys
from pathlib import Path
from datetime import date
import argparse

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.generators.pdf_generator import PDFGenerator
from src.utils.logger import logger


def main():
    """Gera relatório PDF"""
    
    parser = argparse.ArgumentParser(description='Gerar relatório PDF LogiNexo')
    parser.add_argument(
        '--mes',
        type=str,
        default=date.today().strftime('%Y-%m-01'),
        help='Mês de referência (formato: YYYY-MM-DD)'
    )
    parser.add_argument(
        '--output',
        type=str,
        help='Caminho do arquivo de saída (opcional)'
    )
    
    args = parser.parse_args()
    
    # Converter data
    data_ref = date.fromisoformat(args.mes)
    
    logger.info("="*60)
    logger.info("GERAÇÃO DE RELATÓRIO PDF - LogiNexo")
    logger.info("="*60)
    logger.info(f"Mês de referência: {data_ref.strftime('%B/%Y')}")
    
    # Gerar PDF
    generator = PDFGenerator(data_ref)
    
    try:
        output_path = generator.generate_report(args.output)
        
        logger.info("="*60)
        logger.success(f"Relatório gerado com sucesso!")
        logger.info(f"Arquivo: {output_path}")
        logger.info("="*60)
        
        print(f"\n✅ PDF disponível em: {output_path}\n")
        
    except Exception as e:
        logger.error(f"Erro ao gerar relatório: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

---

## TAREFA 4: CRIAR __INIT__.PY

**Arquivo:** `src/generators/__init__.py`

```python
# LogiNexo - Generators Module
```

---

## INSTRUÇÕES DE EXECUÇÃO

**Modo:** Agent-Assisted

**Sequência:**

1. ✅ Criar `src/generators/pdf_generator.py`
2. ✅ Criar `src/generators/chart_generator.py`
3. ✅ Criar `src/generators/__init__.py`
4. ✅ Criar `scripts/generate_pdf_report.py`
5. ✅ Dar permissão de execução ao script
6. ✅ Executar geração de PDF

**Após implementar:**

```bash
chmod +x scripts/generate_pdf_report.py

# Gerar relatório do mês atual
python scripts/generate_pdf_report.py

# Ou especificar mês
python scripts/generate_pdf_report.py --mes 2026-01-01
```

**Output esperado:**
```
============================================================
GERAÇÃO DE RELATÓRIO PDF - LogiNexo
============================================================
Mês de referência: Janeiro/2026
Gerando relatório PDF: 2026-01-01
Relatório gerado: outputs/2026-01/LogiNexo_Relatorio_2026-01.pdf
============================================================
✅ Relatório gerado com sucesso!
Arquivo: outputs/2026-01/LogiNexo_Relatorio_2026-01.pdf
============================================================

✅ PDF disponível em: outputs/2026-01/LogiNexo_Relatorio_2026-01.pdf
```

**Me mostre:**
- Confirmação de arquivos criados
- Output da geração
- Caminho do PDF gerado
- Se conseguiu abrir o PDF

---

**MODO:** Agent-Assisted  
**LINGUAGEM:** Português BR

**ESTE É O PROMPT FINAL! VAMOS FECHAR COM CHAVE DE OURO!** 🎉📄🚀
