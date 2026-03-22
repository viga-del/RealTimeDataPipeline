import requests
import pandas as pd
import time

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
                df = pd.DataFrame([{
                    "bitcoin": data["bitcoin"]["usd"],
                    "ethereum": data["ethereum"]["usd"],
                    "timestamp": pd.Timestamp.now()
                }])

                df.to_csv("crypto.csv", mode='a', header=False, index=False)
                print(df)

                time.sleep(15)   # normal delay

            else:
                print("⚠️ Unexpected data:", data)
                time.sleep(20)

        elif response.status_code == 429:
            print("🚫 Rate limit hit. Waiting 60 seconds...")
            time.sleep(60)   # BIG wait
            continue

        else:
            print("⚠️ API error:", response.status_code)
            time.sleep(30)

    except Exception as e:
        print("❌ Error:", e)
        time.sleep(30)