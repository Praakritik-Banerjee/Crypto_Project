import pandas as pd
import mysql.connector
import os

conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="root",
    database="crypto_db_2"
)

cursor = conn.cursor()

print("🚀 Starting import...")

for file in os.listdir("."):

    if file.endswith(".csv"):

        print(f"📂 Processing: {file}")

        try:
            df = pd.read_csv(file)

            # ---------- DETECT COLUMNS ----------
            cols = [c.lower() for c in df.columns]

            # Find date column
            date_col = None
            for c in cols:
                if "date" in c:
                    date_col = c
                    break

            # Find price column
            price_col = None
            for c in cols:
                if "price" in c or "close" in c:
                    price_col = c
                    break

            if not date_col or not price_col:
                print(f"⚠ Skipped (no usable columns): {file}")
                continue

            # Fix column names
            df.columns = [c.lower() for c in df.columns]

            # ---------- COIN NAME ----------
            coin_name = file.replace("coin_", "").replace(".csv", "").replace("-", "").upper()

            df = df.head(500)

            for _, row in df.iterrows():
                cursor.execute(
                    """
                    INSERT INTO crypto_prices (coin, price, date)
                    VALUES (%s, %s, %s)
                    """,
                    (
                        coin_name,
                        float(row[price_col]),
                        row[date_col]
                    )
                )

            print(f"✅ Imported: {file}")

        except Exception as e:
            print(f"❌ Error in {file}: {e}")

conn.commit()
conn.close()

print("🎉 ALL DATA IMPORTED SUCCESSFULLY")