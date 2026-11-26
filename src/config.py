from pathlib import Path

PROJEKT_GYOKER = Path(__file__).resolve().parents[1]
ADAT_MAPPA = PROJEKT_GYOKER / "data"
MODELL_MAPPA = PROJEKT_GYOKER / "models"
EREDMENY_MAPPA = PROJEKT_GYOKER / "reports"

ADATFAJL = ADAT_MAPPA / "SMSSpamCollection"
ADATFORRAS_URL = (
    "https://archive.ics.uci.edu/static/public/228/"
    "sms+spam+collection.zip"
)

VELETLEN_MAG = 42

CIKKEK = ["ham", "spam"]
TESZT_ARANY = 0.20

MODEL_DIR = MODELL_MAPPA
REPORT_DIR = EREDMENY_MAPPA
RANDOM_STATE = VELETLEN_MAG
TEST_SIZE = TESZT_ARANY
LABELS = CIKKEK
