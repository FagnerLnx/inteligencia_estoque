#!/usr/bin/env python3
"""
Script de configuração inicial do LogiNexo

Executa:
1. Cria pastas necessárias
2. Inicializa banco de dados SQLite
3. Testa conexão com APIs
4. Gera arquivo .env se não existir
"""

import sys
from pathlib import Path
import shutil

# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.utils.logger import logger
from src.database.models import init_database


def create_directories():
    """Cria estrutura de diretórios"""
    logger.info("Criando diretórios...")
    
    dirs = [
        "data/raw/ibge",
        "data/raw/fgv",
        "data/raw/b3",
        "data/processed",
        "data/cache",
        "data/database",
        "data/backups",
        "outputs",
        "logs",
        "assets"
    ]
    
    for dir_path in dirs:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
        logger.debug(f"✓ {dir_path}")
    
    logger.success("Diretórios criados com sucesso!")


def setup_env_file():
    """Cria arquivo .env a partir do .env.example"""
    logger.info("Configurando .env...")
    
    env_example = Path(".env.example")
    env_file = Path(".env")
    
    if env_file.exists():
        logger.warning(".env já existe, pulando...")
        return
    
    if not env_example.exists():
        logger.error(".env.example não encontrado!")
        return
    
    shutil.copy(env_example, env_file)
    logger.success(".env criado! EDITE com suas credenciais.")


def initialize_database():
    """Inicializa banco de dados SQLite"""
    logger.info("Inicializando banco de dados...")
    
    try:
        init_database()
        logger.success("Banco de dados criado com sucesso!")
    except Exception as e:
        logger.error(f"Erro ao criar banco: {e}")
        raise


def test_dependencies():
    """Testa se dependências principais estão instaladas"""
    logger.info("Verificando dependências...")
    
    required = [
        "pandas",
        "sqlalchemy",
        "requests",
        "streamlit",
        "reportlab"
    ]
    
    missing = []
    
    for pkg in required:
        try:
            __import__(pkg)
            logger.debug(f"✓ {pkg}")
        except ImportError:
            missing.append(pkg)
            logger.warning(f"✗ {pkg} não encontrado")
    
    if missing:
        logger.error(f"Dependências faltando: {', '.join(missing)}")
        logger.info("Execute: pip install -r requirements.txt")
        sys.exit(1)
    
    logger.success("Todas dependências instaladas!")


def main():
    """Função principal"""
    logger.info("=" * 60)
    logger.info("LogiNexo - Setup Inicial")
    logger.info("=" * 60)
    
    try:
        test_dependencies()
        create_directories()
        setup_env_file()
        initialize_database()
        
        logger.info("=" * 60)
        logger.success("Setup concluído com sucesso!")
        logger.info("=" * 60)
        logger.info("\nPróximos passos:")
        logger.info("1. Edite o arquivo .env com suas credenciais")
        logger.info("2. Execute: streamlit run src/dashboard/app.py")
        logger.info("3. Ou: python scripts/collect_monthly.py --mes 2026-02")
        
    except Exception as e:
        logger.error(f"Erro durante setup: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
