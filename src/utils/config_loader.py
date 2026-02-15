"""
Carregador de configurações do config.yaml
"""

import yaml
from pathlib import Path
from typing import Any, Dict

class ConfigLoader:
    """Carrega e gerencia configurações do projeto"""
    
    def __init__(self, config_path: str = "config.yaml"):
        self.config_path = Path(config_path)
        self._config: Dict[str, Any] = {}
        self.load()
    
    def load(self):
        """Carrega configurações do arquivo YAML"""
        if not self.config_path.exists():
            raise FileNotFoundError(f"Config file not found: {self.config_path}")
        
        with open(self.config_path, 'r', encoding='utf-8') as f:
            self._config = yaml.safe_load(f)
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Obtém valor de configuração usando dot notation
        
        Exemplo:
            config.get('database.path')
            config.get('collectors.ibge.enabled', default=True)
        """
        keys = key.split('.')
        value = self._config
        
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
                if value is None:
                    return default
            else:
                return default
        
        return value
    
    @property
    def all(self) -> Dict[str, Any]:
        """Retorna todas as configurações"""
        return self._config


# Instância global
config = ConfigLoader()

__all__ = ["config", "ConfigLoader"]
