from src.config import settings
from src.utils.logging_config import setup_logging
from src.services.csv_processor import CsvProcessorService # <-- Importa il nuovo servizio
import logging

# Eseguiamo la configurazione del logger PRIMA di tutto
setup_logging()

logger = logging.getLogger(__name__)

def run_converter():
    logger.info("--- Avvio del Convertitore Industriale ---")
    
    # 1. Inizializza il nostro servizio
    processor = CsvProcessorService()
    
    # 2. Chiamiamo il metodo per elaborare un file specifico
    # (Il nome "sensor_data.csv" un giorno arriverà da fuori,
    # ma per ora lo scriviamo qui)
    try:
        valid_data = processor.process_file("sensor_data.csv")
        
        if valid_data:
            logger.info(f"Elaborazione completata. Trovate {len(valid_data)} letture valide.")
            # Per ora stampiamo solo la prima per conferma
            logger.debug(f"Prima lettura valida: {valid_data[0]}")
        else:
            logger.warning("Elaborazione completata, ma non sono state trovate letture valide.")
            
    except Exception as e:
        logger.critical(f"E' avvenuto un errore fatale non gestito nel main: {e}")

    logger.info("--- Fine del Convertitore Industriale ---")


if __name__ == "__main__":
    run_converter()