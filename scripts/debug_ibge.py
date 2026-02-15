import sidrapy
import pandas as pd
from datetime import date

def debug_ibge():
    print("Testing IBGE Collection...")
    
    # Test parameters
    table_code = '1612' # Capacidade útil
    period = '2025' # Tabela anual use ano
    
    print(f"Requesting Table {table_code} for period {period}...")
    
    try:
        df = sidrapy.get_table(
            table_code=table_code,
            territorial_level='1',  # Brasil
            ibge_territorial_code='all',
            period=period
        )
        
        print("\n--- Raw DataFrame Head ---")
        print(df.head())
        
        print("\n--- DataFrame Info ---")
        print(df.info())
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    debug_ibge()
