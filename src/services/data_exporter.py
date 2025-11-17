import csv
import logging
from pathlib import Path
from typing import List
from src.config import settings
from src.models.sensor_reading import SensorReading

logger = logging.getLogger(__name__)

class DataExporterService:
    """
    Questo servizio si occupa di scrivere i dati validati
    su un file di output.
    """
    
    def export_to_csv(self, valid_readings: List[SensorReading], file_name: str):
        """
        Scrive una lista di SensorReading in un file CSV
        nella cartella di output.
        """
        
        # 1. Assicurati che la cartella di output esista
        settings.OUTPUT_PATH.mkdir(parents=True, exist_ok=True)
        
        # 2. Definisci il percorso completo del file di output
        output_file_path = settings.OUTPUT_PATH / file_name
        
        logger.info(f"Inizio esportazione di {len(valid_readings)} righe valide su: {output_file_path}")
        
        try:
            with output_file_path.open(mode='w', encoding='utf-8', newline='') as outfile:
                # Usiamo csv.writer
                writer = csv.writer(outfile)
                
                # 3. Scriviamo l'intestazione (header)
                header = ["timestamp", "sensor_id", "temperature", "humidity"]
                writer.writerow(header)
                
                # 4. Iteriamo sui nostri oggetti SensorReading e scriviamo i dati
                rows_written = 0
                for reading in valid_readings:
                    row = [
                        reading.timestamp.isoformat(), # Convertiamo il datetime in stringa
                        reading.sensor_id,
                        reading.temperature,
                        reading.humidity
                    ]
                    writer.writerow(row)
                    rows_written += 1
            
            logger.info(f"Esportazione completata. Scritte {rows_written} righe.")
            
        except Exception as e:
            logger.error(f"Errore critico durante l'esportazione su file: {e}")