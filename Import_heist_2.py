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

print("Reading dataset...")

df = pd.read_csv("BitcoinHeistData.csv", nrows=50000)

print("Preparing batch insert...")

data = []

for _, row in df.iterrows():
    data.append((
        row['address'],
        int(row['year']),
        int(row['day']),
        int(row['length']),
        float(row['weight']),
        int(row['count']),
        int(row['looped']),
        int(row['neighbors']),
        float(row['income']),
        row['label']
    ))

print("Inserting into MySQL...")

cursor.executemany(
    """
    INSERT INTO heist_data
    (address,year,day,length,weight,count_tx,looped,neighbors,income,label)
    VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """,
    data
)

conn.commit()
conn.close()

print("✅ FAST IMPORT COMPLETED")