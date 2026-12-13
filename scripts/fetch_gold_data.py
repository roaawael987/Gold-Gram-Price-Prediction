"""
Fetch daily XAU/USD OHLC data from Polygon.

Set POLYGON_API_KEY in your environment or in a local .env file.
Never commit .env or API credentials to GitHub.
"""
import csv
import os
from datetime import datetime

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("POLYGON_API_KEY")
if not API_KEY:
    raise RuntimeError("Missing POLYGON_API_KEY. Add it to your local .env file.")

URL = "https://api.polygon.io/v2/aggs/ticker/C:XAUUSD/range/1/day/2022-04-30/2025-04-30"
PARAMS = {
    "adjusted": "true",
    "sort": "asc",
    "limit": 10000,
    "apiKey": API_KEY,
}

response = requests.get(URL, params=PARAMS, timeout=30)
response.raise_for_status()
payload = response.json()

output_path = os.path.join("Data", "gold_prices_api.csv")
os.makedirs("Data", exist_ok=True)

with open(output_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Date", "open", "high", "low", "close"])
    for item in payload.get("results", []):
        date = datetime.fromtimestamp(item["t"] / 1000).strftime("%Y-%m-%d")
        writer.writerow([date, item["o"], item["h"], item["l"], item["c"]])

print(f"Saved {len(payload.get('results', []))} records to {output_path}")
