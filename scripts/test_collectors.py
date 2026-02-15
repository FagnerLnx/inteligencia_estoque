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
