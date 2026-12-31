"""Download the public Sample Superstore CSV into data/ with its original filename."""
from pathlib import Path
import requests

URL = "https://raw.githubusercontent.com/DataScienceRoadMapDSRM/Tableau-Dashboards-info/main/Sample%20-%20Superstore.csv"
DEST = Path(__file__).resolve().parent / "data" / "Sample - Superstore.csv"
DEST.parent.mkdir(parents=True, exist_ok=True)

if DEST.exists() and DEST.stat().st_size > 100_000:
    print(f"Dataset already exists: {DEST}")
else:
    print("Downloading Sample Superstore CSV...")
    response = requests.get(URL, timeout=60)
    response.raise_for_status()
    if len(response.content) < 100_000 or b"Order Date" not in response.content[:10000]:
        raise RuntimeError("Downloaded file did not look like the expected Superstore CSV.")
    DEST.write_bytes(response.content)
    print(f"Saved {len(response.content):,} bytes to: {DEST}")
