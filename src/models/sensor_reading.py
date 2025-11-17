import datetime
from dataclasses import dataclass

@dataclass
class SensorReading:
    """
    Un modello di dati che rappresenta una singola lettura 
    da un sensore, così come ci aspettiamo di trovarla nel CSV.
    """
    timestamp: datetime.datetime
    sensor_id: str
    temperature: float
    humidity: float

    def is_valid(self) -> bool:
        """
        Un semplice metodo di validazione d'esempio.
        Possiamo renderlo molto più complesso in seguito.
        """
        if self.temperature < -50 or self.temperature > 150:
            return False
        if self.humidity < 0 or self.humidity > 100:
            return False
        if not self.sensor_id:
            return False
        return True