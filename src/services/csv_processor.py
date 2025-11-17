import csv
import logging
from datetime import datetime
from pathlib import Path
from typing import List

from src.config import settings # Importiamo i nostri percorsi
from src.models.sensor_reading import SensorReading # Importiamo il nostro modello

# Otteniamo un logger per questo modulo (file)
logger = logging.getLogger(__name__)

class CsvProcessorService:
    """
    Questo servizio si occupa di tutto ciò che riguarda
    la lettura e la validazione dei file CSV.
    """
    
    def process_file(self, file_name: str) -> List[SensorReading]:
        """
        Elabora un singolo file CSV, lo valida e restituisce
        una lista di letture valide.
        """
        # Costruiamo il percorso completo del file di input
        # usando il nostro / operatore magico di pathlib
        input_file_path = settings.INPUT_PATH / file_name
        
        logger.info(f"Inizio elaborazione del file: {input_file_path}")
        
        valid_readings: List[SensorReading] = []
        total_rows = 0
        invalid_rows = 0
        
        try:
            with input_file_path.open(mode='r', encoding='utf-8') as infile:
                # Usiamo csv.reader per gestire il formato CSV
                reader = csv.reader(infile)
                
                # Saltiamo la riga dell'intestazione (header)
                try:
                    next(reader)
                    total_rows = 1 # Iniziamo a contare dall'header
                except StopIteration:
                    logger.warning(f"File vuoto: {file_name}")
                    return [] # File vuoto, non c'è nulla da fare
                
                # Iteriamo su ogni riga del file
                for row in reader:
                    total_rows += 1
                    try:
                        # --- Blocco di Trasformazione e Validazione ---
                        # 1. Tentiamo di "forzare" i dati nella forma del nostro modello
                        timestamp = datetime.fromisoformat(row[0])
                        sensor_id = str(row[1])
                        temperature = float(row[2])
                        humidity = float(row[3])
                        
                        # 2. Creiamo l'oggetto SensorReading
                        reading = SensorReading(
                            timestamp=timestamp,
                            sensor_id=sensor_id,
                            temperature=temperature,
                            humidity=humidity
                        )
                        
                        # 3. Usiamo il metodo di validazione del modello
                        if reading.is_valid():
                            valid_readings.append(reading)
                        else:
                            logger.warning(f"Riga {total_rows}: Dati non validi (es. fuori range): {row}")
                            invalid_rows += 1
                            
                    except (ValueError, IndexError, TypeError) as e:
                        # Se qualcosa va storto (es. float("testo") o riga corta)
                        logger.warning(f"Riga {total_rows}: Formato non valido. Errore: {e}. Riga: {row}")
                        invalid_rows += 1
        
        except FileNotFoundError:
            logger.error(f"File non trovato: {input_file_path}")
            return [] # Restituisce una lista vuota
        except Exception as e:
            logger.critical(f"Errore critico non gestito durante l'elaborazione di {input_file_path}: {e}")
            return []

        # --- Report finale ---
        logger.info(f"Elaborazione file completata: {file_name}")
        logger.info(f"Righe totali lette (incluso header): {total_rows}")
        logger.info(f"Righe valide trovate: {len(valid_readings)}")
        logger.info(f"Righe scartate (non valide o malformate): {invalid_rows}")
        
        return valid_readings