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
    # Usar date(2026, 1, 1) se quisermos coincidir com os dados simulados
    # Ou a data do prompt user (2024, 12, 1), mas acho melhor usar a que temos dados
    # Meus dados simulados foram para 2026-01-01
    data_ref = date(2026, 1, 1) 
    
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
