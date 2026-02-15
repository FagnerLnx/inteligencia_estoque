# LogiNexo - Monitor de Inventário

Sistema automatizado para coleta, processamento e geração de relatórios sobre gestão de estoque e inventário no Brasil.

## Instalação

1. Clone o repositório
2. Crie ambiente virtual: `python3 -m venv venv`
3. Ative: `source venv/bin/activate`
4. Instale dependências: `pip install -r requirements.txt`
5. Configure: `cp .env.example .env` e edite com suas credenciais
6. Setup inicial: `python scripts/setup_initial.py`

## Uso Rápido

### Via Dashboard (Recomendado)
```bash
streamlit run src/dashboard/app.py
```
Acesse: http://localhost:8501

### Via Scripts CLI

**Coletar dados do mês:**
```bash
python scripts/collect_monthly.py --mes 2026-02
```

**Gerar relatório:**
```bash
python scripts/generate_report.py --mes 2026-02
```

**Backup do banco:**
```bash
python scripts/backup_database.py
```

## Estrutura

- `src/collectors/` - Coleta de dados (IBGE, B3, FGV)
- `src/processors/` - Processamento e cálculo de KPIs
- `src/generators/` - Geração de relatórios PDF
- `src/dashboard/` - Interface Streamlit
- `data/` - Armazenamento de dados
- `outputs/` - Relatórios gerados

## Documentação

Ver `docs/USER_GUIDE.md` para guia completo de uso.

## Tecnologias

Python 3.10+ | SQLite | Streamlit | ReportLab | pandas | matplotlib

## Autor

Fagner Peçanha de Oliveira  
LogiNexo - Conectando Dados a Decisões Logísticas
