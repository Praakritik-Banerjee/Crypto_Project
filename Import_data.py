import pandas as pd
import mysql.connector

conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="root",
    database="crypto_db_2",
    auth_plugin='mysql_native_password'
)

cursor = conn.cursor()

def clean_number(x):
    try:
        x = str(x).replace(',', '').replace('B','e9').replace('M','e6')
        return float(eval(x))
    except:
        return 0

# ---------- IMPORT 2021 DATA ----------
print("Importing 2021 dataset...")
df1 = pd.read_csv("Cryptocurrency_Dataset_2021.csv")
df1.columns = df1.columns.str.lower()

for _, row in df1.iterrows():
    cursor.execute(
        """
        INSERT INTO crypto_market
        (symbol,name,price,change_value,change_percent,market_cap,volume_24h,circulating_supply)
        VALUES(%s,%s,%s,%s,%s,%s,%s,%s)
        """,
        (
            row['symbol'],
            row['name'],
            clean_number(row['price (intraday)']),
            clean_number(row['change']),
            clean_number(row['% change']),
            clean_number(row['market cap']),
            clean_number(row['volume in currency (24hr)']),
            clean_number(row['circulating supply'])
        )
    )

# ---------- IMPORT 2023 DATA ----------
print("Importing 2023 dataset...")
df2 = pd.read_csv("Cryptocurrency_Dataset_2023.csv")
df2.columns = df2.columns.str.lower()

for _, row in df2.iterrows():
    cursor.execute(
        """
        INSERT INTO crypto_market
        (symbol,name,price,change_value,change_percent,market_cap,volume_24h,circulating_supply)
        VALUES(%s,%s,%s,%s,%s,%s,%s,%s)
        """,
        (
            row['symbol'],
            row['name'],
            clean_number(row[df2.columns[2]]),
            clean_number(row[df2.columns[3]]),
            clean_number(row[df2.columns[4]]),
            clean_number(row[df2.columns[5]]),
            clean_number(row[df2.columns[6]]),
            clean_number(row[df2.columns[7]])
        )
    )

conn.commit()
conn.close()

print("✅ BOTH DATASETS IMPORTED SUCCESSFULLY")