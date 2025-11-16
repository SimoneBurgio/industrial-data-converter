import logging
import sys
from src.config import settings # Importiamo le nostre impostazioni!

def setup_logging():
    """
    Configura il logger principale per l'applicazione.
    """
    
    # 1. Assicurati che la cartella dei log esista
    # Usiamo il nostro Path "intelligente" dalle impostazioni
    settings.LOG_PATH.mkdir(parents=True, exist_ok=True)
    
    # 2. Definisci il percorso completo del file di log
    log_file_path = settings.LOG_PATH / settings.LOG_FILE_NAME

    # 3. Configura il logger
    # Questo è il formato professionale che abbiamo definito
    log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    # Usiamo 'basicConfig' per una configurazione semplice ma potente
    logging.basicConfig(
        level=logging.INFO, # Livello minimo di log da registrare
        format=log_format,
        handlers=[
            logging.FileHandler(log_file_path), # Salva i log su file
            logging.StreamHandler(sys.stdout)  # Stampa i log anche sulla console
        ]
    )
    
    # Crea un logger "radice" per il nostro progetto
    logger = logging.getLogger("industrial_converter")
    logger.info("Logging configurato con successo.")