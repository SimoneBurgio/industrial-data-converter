import os
from pathlib import Path
from dotenv import load_dotenv

# Carica le variabili dal file .env (se esiste)
# Questo legge il tuo file .env e "spara" i valori
# nell'ambiente del sistema operativo per questo script.
load_dotenv()

# --- Percorsi Principali ---

# Leggiamo il valore della variabile "INPUT_PATH" dall'ambiente
# Se non la trova, usa 'data/input/' come valore di default
INPUT_PATH_STR = os.getenv("INPUT_PATH", "data/input/")

# Leggiamo il valore di "OUTPUT_PATH"
OUTPUT_PATH_STR = os.getenv("OUTPUT_PATH", "data/output/")

# Convertiamo le stringhe in oggetti Path "intelligenti"
INPUT_PATH = Path(INPUT_PATH_STR)
OUTPUT_PATH = Path(OUTPUT_PATH_STR)


# --- Configurazione Log ---
LOG_PATH_STR = os.getenv("LOG_PATH", "logs/")
LOG_FILE_NAME = os.getenv("LOG_FILE_NAME", "converter.log")

LOG_PATH = Path(LOG_PATH_STR)