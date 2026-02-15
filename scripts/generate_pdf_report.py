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
