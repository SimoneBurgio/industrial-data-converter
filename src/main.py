# Importiamo le nostre nuove funzioni
from src.config import settings
from src.utils.logging_config import setup_logging

# Importiamo 'logging' per poter loggare da questo file
import logging

# Eseguiamo la configurazione del logger PRIMA di tutto
# Così possiamo loggare ogni cosa che succede dopo
setup_logging()

# Otteniamo un logger per questo specifico file
# (il nome 'src.main' verrà usato nel log)
logger = logging.getLogger(__name__)


def run_converter():
    logger.info("--- Avvio del Convertitore Industriale ---")
    
    logger.debug("Questo messaggio NON apparirà (il livello è INFO)")
    
    logger.info(f"Cartella di INPUT: {settings.INPUT_PATH}")
    logger.info(f"Cartella di OUTPUT: {settings.OUTPUT_PATH}")
    
    logger.warning("Esempio di un avviso")
    logger.error("Esempio di un errore")
    
    logger.info("--- Conversione completata (simulazione) ---")


if __name__ == "__main__":
    run_converter()