"""
Configuração centralizada de logging para o sistema LogiNexo
"""

from loguru import logger
import sys
from pathlib import Path

# Configurar diretório de logs
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

# Remover handler padrão
logger.remove()

# Handler para console (INFO e acima)
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>",
    level="INFO",
    colorize=True
)

# Handler para arquivo (DEBUG e acima)
logger.add(
    LOG_DIR / "loginexo.log",
    rotation="10 MB",
    retention="30 days",
    compression="zip",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level="DEBUG"
)

# Handler para erros (ERROR e acima)
logger.add(
    LOG_DIR / "errors.log",
    rotation="5 MB",
    retention="60 days",
    compression="zip",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level="ERROR"
)

__all__ = ["logger"]
