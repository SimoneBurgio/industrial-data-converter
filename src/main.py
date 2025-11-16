# Importiamo il nostro modulo 'settings' che abbiamo appena creato
from src.config import settings

def run_converter():
    print("--- Avvio del Convertitore Industriale ---")
    print(f"File di configurazione caricati con successo.")
    
    print("\n--- Percorsi ---")
    print(f"Cartella di INPUT: {settings.INPUT_PATH}")
    print(f"Tipo di dato: {type(settings.INPUT_PATH)}") # Verifica importante!
    
    print(f"\nCartella di OUTPUT: {settings.OUTPUT_PATH}")
    
    print(f"\n--- Logging ---")
    print(f"Cartella di LOG: {settings.LOG_PATH}")
    print(f"Nome file di LOG: {settings.LOG_FILE_NAME}")

# Questo blocco standard di Python dice:
# "Se qualcuno esegue questo file direttamente (es. 'python src/main.py'),
# allora avvia la funzione run_converter()"
if __name__ == "__main__":
    run_converter()