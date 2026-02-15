# PROMPT 3: IMPLEMENTAR PROCESSAMENTO E CÁLCULO DE KPIs

## CONTEXTO

Você está desenvolvendo o sistema **LogiNexo - Monitor de Inventário**.

Já temos:
✅ Estrutura do projeto completa
✅ Coletores funcionando (34 registros no banco)
✅ Banco de dados SQLite operacional

Agora vamos implementar o **módulo de processamento** que transforma dados brutos em KPIs (indicadores).

**Workspace:** `/home/casa/inteligencia_estoque`

---

## OBJETIVO

Criar processadores que:
1. **Limpam dados** (remove duplicatas, outliers, normaliza)
2. **Calculam KPIs** (giro de estoque, acuracidade, perdas)
3. **Geram benchmarks** (médias setoriais, percentis, tendências)
4. **Analisam tendências** (alta, estável, queda)

---

## TAREFA 1: IMPLEMENTAR DATA_CLEANER.PY

**Arquivo:** `src/processors/data_cleaner.py`

```python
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
```

---

## TAREFA 2: IMPLEMENTAR INDICATOR_CALCULATOR.PY

**Arquivo:** `src/processors/indicator_calculator.py`

```python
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
```

---

## TAREFA 3: IMPLEMENTAR BENCHMARK_ENGINE.PY

**Arquivo:** `src/processors/benchmark_engine.py`

```python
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
```

---

## TAREFA 4: CRIAR SCRIPT DE TESTE

**Arquivo:** `scripts/test_processing.py`

```python
#!/usr/bin/env python3
"""
Script para testar processamento de dados
"""

import sys
from pathlib import Path
from datetime import date, timedelta

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.processors.data_cleaner import DataCleaner
from src.processors.indicator_calculator import IndicatorCalculator
from src.processors.benchmark_engine import BenchmarkEngine
from src.utils.logger import logger


def test_processing():
    """Testa pipeline completo de processamento"""
    
    logger.info("="*60)
    logger.info("TESTE DE PROCESSAMENTO - LogiNexo")
    logger.info("="*60)
    
    # Data de referência
    data_ref = date(2024, 12, 1)
    
    # 1. Limpeza de dados
    logger.info("\n1. Testando limpeza de dados...")
    cleaner = DataCleaner()
    df_clean = cleaner.clean_all()
    logger.info(f"Dados limpos: {len(df_clean)} registros")
    
    # 2. Cálculo de indicadores
    logger.info("\n2. Calculando indicadores por setor...")
    calculator = IndicatorCalculator()
    
    setores = ['Automotivo', 'Consumo', 'Indústria', 'Logística']
    indicadores_salvos = 0
    
    for setor in setores:
        indicadores = calculator.calculate_all(data_ref, setor)
        if indicadores:
            if calculator.save_to_database(indicadores):
                indicadores_salvos += 1
                logger.info(f"  ✓ {setor}: Indicadores salvos")
        else:
            logger.info(f"  - {setor}: Sem dados")
    
    # 3. Geração de benchmarks
    logger.info("\n3. Gerando benchmarks...")
    benchmark_engine = BenchmarkEngine()
    
    periodo_inicio = data_ref - timedelta(days=90)  # 3 meses
    periodo_fim = data_ref
    
    benchmarks_salvos = 0
    for setor in setores:
        benchmark = benchmark_engine.generate_benchmark(
            periodo_inicio, periodo_fim, setor
        )
        if benchmark:
            if benchmark_engine.save_to_database(benchmark):
                benchmarks_salvos += 1
                logger.info(f"  ✓ {setor}: Benchmark salvo")
    
    # Resumo
    logger.info("\n" + "="*60)
    logger.info("RESUMO DO PROCESSAMENTO")
    logger.info("="*60)
    logger.info(f"Dados limpos: {len(df_clean)} registros")
    logger.info(f"Indicadores salvos: {indicadores_salvos} setores")
    logger.info(f"Benchmarks salvos: {benchmarks_salvos} setores")
    logger.info("="*60)
    
    if indicadores_salvos > 0:
        logger.success("✅ Processamento concluído com sucesso!")
    else:
        logger.warning("⚠️ Nenhum indicador foi gerado")


if __name__ == "__main__":
    test_processing()
```

---

## INSTRUÇÕES DE EXECUÇÃO

**Modo:** Agent-Assisted (me mostre o progresso)

**Sequência:**

1. ✅ Criar `data_cleaner.py`
2. ✅ Criar `indicator_calculator.py`
3. ✅ Criar `benchmark_engine.py`
4. ✅ Criar `test_processing.py`
5. ✅ Criar `__init__.py` vazio em `src/processors/`
6. ✅ Executar teste

**Após implementar, execute:**

```bash
chmod +x scripts/test_processing.py
python scripts/test_processing.py
```

**Me mostre:**
- Confirmação de que arquivos foram criados
- Output do teste (quantos indicadores e benchmarks gerados)
- Possíveis erros

---

**MODO:** Agent-Assisted  
**LINGUAGEM:** Português BR

**PODE COMEÇAR!** 🚀
