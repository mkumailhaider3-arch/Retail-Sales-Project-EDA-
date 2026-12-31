from pathlib import Path
from urllib.request import urlopen
import shutil

DATA_DIR = Path(__file__).parent / "data"
DATA_FILE = DATA_DIR / "Sample - Superstore.csv"
DATA_URL = "https://raw.githubusercontent.com/DataScienceRoadMapDSRM/Tableau-Dashboards-info/main/Sample%20-%20Superstore.csv"

def ensure_dataset():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if DATA_FILE.exists() and DATA_FILE.stat().st_size > 100_000:
        return DATA_FILE
    try:
        with urlopen(DATA_URL, timeout=45) as response, open(DATA_FILE, "wb") as out:
            shutil.copyfileobj(response, out)
    except Exception as exc:
        if DATA_FILE.exists():
            DATA_FILE.unlink()
        raise RuntimeError(
            "Sample - Superstore.csv is missing. Automatic download from the public dataset source failed. "
            "Download the CSV and place it at data/Sample - Superstore.csv."
        ) from exc
    if DATA_FILE.stat().st_size < 100_000:
        raise RuntimeError("Downloaded dataset appears incomplete.")
    return DATA_FILE

if __name__ == "__main__":
    print(f"Dataset ready: {ensure_dataset()}")
