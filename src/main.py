from src.config import settings
from src.utils.logging_config import setup_logging
from src.services.csv_processor import CsvProcessorService
from src.services.data_exporter import DataExporterService # <-- 1. Importa il nuovo servizio

import logging

# Eseguiamo la configurazione del logger PRIMA di tutto
setup_logging()

logger = logging.getLogger(__name__)

def run_converter():
    logger.info("--- Avvio del Convertitore Industriale ---")
    
    # Definiamo i nomi dei file qui per chiarezza
    input_file = "sensor_data.csv"
    output_file = "valid_sensor_data.csv"
    
    # 1. Inizializza i servizi
    processor = CsvProcessorService()
    exporter = DataExporterService() # <-- 2. Crea un'istanza dell'esportatore
    
    try:
        # --- FASE 1: LETTURA E VALIDAZIONE ---
        valid_data = processor.process_file(input_file)
        
        # --- FASE 2: ESPORTAZIONE ---
        if valid_data:
            logger.info(f"Elaborazione completata. Trovate {len(valid_data)} letture valide.")
            
            # 3. Chiama il metodo di esportazione
            exporter.export_to_csv(valid_data, output_file)
            
        else:
            logger.warning("Elaborazione completata, ma non sono state trovate letture valide. Nessun file esportato.")
            
    except Exception as e:
        logger.critical(f"E' avvenuto un errore fatale non gestito nel main: {e}")

    logger.info("--- Fine del Convertitore Industriale ---")


if __name__ == "__main__":
    run_converter()