import requests
import pandas as pd
import sqlite3
import time

# Connect to database (creates file if not exists)
conn = sqlite3.connect("crypto.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS crypto_prices (
    bitcoin REAL,
    ethereum REAL,
    timestamp TEXT
)
""")

url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"

headers = {
    "User-Agent": "Mozilla/5.0"
}

while True:
    try:
        response = requests.get(url, headers=headers)

        if response.status_code == 200:
            data = response.json()

            if "bitcoin" in data and "ethereum" in data:
                btc = data["bitcoin"]["usd"]
                eth = data["ethereum"]["usd"]
                timestamp = pd.Timestamp.now()

                # Insert into database
                cursor.execute("""
                INSERT INTO crypto_prices (bitcoin, ethereum, timestamp)
                VALUES (?, ?, ?)
                """, (btc, eth, str(timestamp)))

                conn.commit()

                print(btc, eth, timestamp)

                time.sleep(15)

        elif response.status_code == 429:
            print("Rate limit hit, waiting...")
            time.sleep(60)

    except Exception as e:
        print("Error:", e)
        time.sleep(30)