"""
Base Collector - Classe abstrata para todos os coletores de dados
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional
from datetime import date, datetime
import hashlib
import json
from pathlib import Path

from src.utils.logger import logger
from src.database.models import get_session, DadoBruto, FonteDados


class BaseCollector(ABC):
    """
    Classe base para todos os coletores de dados.
    Define interface padrão e métodos comuns.
    """
    
    def __init__(self, source_name: str, source_type: str, url_base: str = None):
        """
        Inicializa o coletor
        
        Args:
            source_name: Nome da fonte (ex: "IBGE/SIDRA")
            source_type: Tipo ("API", "Scraper", "Manual")
            url_base: URL base da fonte
        """
        self.source_name = source_name
        self.source_type = source_type
        self.url_base = url_base
        self.collected_data: List[Dict] = []
        
        # Garantir que fonte existe no banco
        self._register_source()
        
        logger.info(f"Coletor {source_name} inicializado")
    
    def _register_source(self):
        """Registra ou atualiza a fonte no banco de dados"""
        session = get_session()
        
        try:
            fonte = session.query(FonteDados).filter_by(
                nome=self.source_name
            ).first()
            
            if not fonte:
                fonte = FonteDados(
                    nome=self.source_name,
                    tipo=self.source_type,
                    url_base=self.url_base,
                    ativo=True
                )
                session.add(fonte)
                session.commit()
                logger.info(f"Fonte {self.source_name} registrada no banco")
            
            self.fonte_id = fonte.id
            
        except Exception as e:
            logger.error(f"Erro ao registrar fonte: {e}")
            session.rollback()
        finally:
            session.close()
    
    @abstractmethod
    def collect(self, data_ref: date, **kwargs) -> List[Dict]:
        """
        Método principal de coleta. Deve ser implementado por cada coletor.
        
        Args:
            data_ref: Data de referência dos dados (mês/ano)
            **kwargs: Parâmetros específicos do coletor
        
        Returns:
            Lista de dicionários com dados brutos
        """
        pass
    
    def generate_hash(self, data: Dict) -> str:
        """
        Gera hash MD5 para detectar duplicatas
        
        Args:
            data: Dicionário com dados
            
        Returns:
            Hash MD5 string
        """
        # Remover campos que mudam (como timestamps)
        data_copy = data.copy()
        data_copy.pop('data_coleta', None)
        data_copy.pop('id', None)
        
        data_string = json.dumps(data_copy, sort_keys=True, default=str)
        return hashlib.md5(data_string.encode()).hexdigest()
    
    def validate_data(self, data: Dict) -> bool:
        """
        Validação básica de dados coletados
        
        Args:
            data: Dicionário com dados
            
        Returns:
            True se válido, False caso contrário
        """
        required_fields = ['data_referencia', 'tipo_dado', 'setor']
        
        # Verificar campos obrigatórios
        if not all(field in data for field in required_fields):
            logger.warning(f"Dados inválidos - campos faltando: {data}")
            return False
        
        # Pelo menos um valor deve existir
        if data.get('valor_numerico') is None and not data.get('valor_texto'):
            logger.warning(f"Dados inválidos - sem valor: {data}")
            return False
        
        return True
    
    def save_to_database(self) -> int:
        """
        Salva dados coletados no banco de dados
        
        Returns:
            Número de registros salvos
        """
        if not self.collected_data:
            logger.warning(f"{self.source_name}: Nenhum dado para salvar")
            return 0
        
        session = get_session()
        saved_count = 0
        duplicate_count = 0
        
        try:
            for item in self.collected_data:
                # Validar dados
                if not self.validate_data(item):
                    continue
                
                # Gerar hash
                data_hash = self.generate_hash(item)
                
                # Verificar duplicata
                exists = session.query(DadoBruto).filter_by(
                    hash_validacao=data_hash
                ).first()
                
                if exists:
                    duplicate_count += 1
                    continue
                
                # Criar registro
                dado = DadoBruto(
                    fonte_id=self.fonte_id,
                    data_referencia=item['data_referencia'],
                    tipo_dado=item['tipo_dado'],
                    setor=item['setor'],
                    regiao=item.get('regiao', 'Nacional'),
                    valor_numerico=item.get('valor_numerico'),
                    valor_texto=item.get('valor_texto'),
                    unidade=item.get('unidade'),
                    payload_completo=item.get('payload_completo', {}),
                    hash_validacao=data_hash,
                    status='coletado'
                )
                
                session.add(dado)
                saved_count += 1
            
            session.commit()
            
            logger.success(
                f"{self.source_name}: {saved_count} novos registros salvos, "
                f"{duplicate_count} duplicatas ignoradas"
            )
            
        except Exception as e:
            logger.error(f"Erro ao salvar dados: {e}")
            session.rollback()
            saved_count = 0
        finally:
            session.close()
        
        return saved_count
    
    def save_raw_file(self, data: any, filename: str):
        """
        Salva arquivo raw em data/raw/[fonte]/
        
        Args:
            data: Dados a salvar (dict, list, string, etc)
            filename: Nome do arquivo
        """
        # Criar diretório da fonte
        raw_dir = Path(f"data/raw/{self.source_name.lower().replace('/', '_')}")
        raw_dir.mkdir(parents=True, exist_ok=True)
        
        filepath = raw_dir / filename
        
        # Salvar conforme tipo
        if isinstance(data, (dict, list)):
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, default=str, ensure_ascii=False)
        else:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(str(data))
        
        logger.debug(f"Arquivo raw salvo: {filepath}")
    
    def run(self, data_ref: date, save_raw: bool = True, **kwargs) -> int:
        """
        Executa coleta completa: coleta + validação + salvamento
        
        Args:
            data_ref: Data de referência
            save_raw: Se True, salva arquivo raw
            **kwargs: Parâmetros do coletor
            
        Returns:
            Número de registros salvos
        """
        logger.info(f"Iniciando coleta: {self.source_name} - {data_ref}")
        
        try:
            # Coletar dados
            self.collected_data = self.collect(data_ref, **kwargs)
            
            if not self.collected_data:
                logger.warning(f"{self.source_name}: Nenhum dado coletado")
                return 0
            
            # Salvar arquivo raw (opcional)
            if save_raw:
                filename = f"{data_ref.strftime('%Y-%m')}.json"
                self.save_raw_file(self.collected_data, filename)
            
            # Salvar no banco
            saved = self.save_to_database()
            
            logger.success(
                f"Coleta concluída: {self.source_name} - "
                f"{len(self.collected_data)} coletados, {saved} salvos"
            )
            
            return saved
            
        except Exception as e:
            logger.error(f"Erro na coleta {self.source_name}: {e}")
            return 0
