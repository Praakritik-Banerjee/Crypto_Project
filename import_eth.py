import pandas as pd
import mysql.connector
from datetime import datetime

print("Starting Ethereum Import...")

conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="root",
    database="crypto_db_2"
)

cursor = conn.cursor()

df = pd.read_csv("Eth_Txs.csv")

print("Rows:", len(df))

# insert wallets
wallets = pd.concat([df['From'], df['To']]).unique()

for w in wallets:
    try:
        cursor.execute(
            "INSERT INTO wallets VALUES(%s)",
            (str(w),)
        )
    except:
        pass

print("Wallets inserted")

for _, row in df.head(50000).iterrows():

    try:
        val = str(row['Value']).replace('Ether','').replace(',','').strip()
        fee = str(row['[TxFee]']).replace('Ether','').replace(',','').strip()

        value = float(val) if val != '' else 0
        tx_fee = float(fee) if fee != '' else 0

        cursor.execute(
            """
            INSERT INTO eth_transactions
            VALUES(%s,%s,%s,%s,%s,%s,%s)
            """,
            (
                str(row['TxHash']),
                str(row['From']),
                str(row['To']),
                value,
                tx_fee,
                int(row['Block']),
                datetime.now()
            )
        )

    except Exception as e:
        print("Row skipped:", e)

conn.commit()
conn.close()

print("✅ Ethereum Data Imported Successfully")