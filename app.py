import streamlit as st
import mysql.connector
import pandas as pd
import plotly.express as px
import networkx as nx
import time
import random
import requests

# ---------- PAGE CONFIG ----------
st.set_page_config(layout="wide", page_title="Crypto Dashboard")

# ---------- STYLE ----------
st.markdown("""
<style>
body { background-color: #0b0e11; color: white; }
h1, h2, h3 { color: #f0b90b; }
</style>
""", unsafe_allow_html=True)

# ---------- DB ----------
conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="root",
    database="crypto_db_2"
)
cur = conn.cursor()

# ---------- TITLE ----------
st.title("💰 Crypto Intelligence Dashboard")

# ---------- HELPER ----------
def format_address(addr):
    if pd.isna(addr):
        return ""
    addr = str(addr)
    return addr[:6] + "..." + addr[-4:]

# ---------- MENU ----------
menu = st.sidebar.selectbox(
    "📊 Menu",
    [
        "Transaction Explorer",
        "Transaction Search",
        "Wallet Analytics",
        "Network Graph",
        "Performance Benchmark",
        "Live Transaction",
        "Price Analysis",
        "Portfolio Analysis",
        "Top Coins"
    ]
)

# ---------- EXPLORER ----------
if menu == "Transaction Explorer":

    st.subheader("📈 Market Overview")

    min_val = st.slider("Minimum Transaction Value", 0, 100000, 1000)

    df = pd.read_sql(
        f"SELECT * FROM eth_transactions WHERE value>{min_val} LIMIT 5000",
        conn
    )

    df['from_address'] = df['from_address'].apply(format_address)
    df['to_address'] = df['to_address'].apply(format_address)

    st.dataframe(df)

    col1, col2 = st.columns(2)
    col1.plotly_chart(px.histogram(df, x="value", template="plotly_dark"))
    col2.plotly_chart(px.scatter(df, y="value", template="plotly_dark"))

# ---------- SEARCH ----------
elif menu == "Transaction Search":

    st.subheader("🔎 Transaction Search")

    search_type = st.selectbox(
        "Search By",
        ["Transaction Hash", "Sender Wallet", "Receiver Wallet"]
    )

    value = st.text_input("Enter Value")

    if st.button("Search"):

        if search_type == "Transaction Hash":
            query = f"SELECT * FROM eth_transactions WHERE tx_hash='{value}'"
        elif search_type == "Sender Wallet":
            query = f"SELECT * FROM eth_transactions WHERE from_address='{value}' LIMIT 200"
        else:
            query = f"SELECT * FROM eth_transactions WHERE to_address='{value}' LIMIT 200"

        df = pd.read_sql(query, conn)

        if df.empty:
            st.warning("No data found")
        else:
            st.dataframe(df)

# ---------- WALLET ----------
elif menu == "Wallet Analytics":

    st.subheader("👛 Wallet Analytics")

    wallet = st.text_input("Enter Wallet Address")

    if wallet:

        inflow = pd.read_sql(
            f"SELECT SUM(value) FROM eth_transactions WHERE to_address='{wallet}'",
            conn
        ).iloc[0, 0]

        outflow = pd.read_sql(
            f"SELECT SUM(value) FROM eth_transactions WHERE from_address='{wallet}'",
            conn
        ).iloc[0, 0]

        inflow = 0 if pd.isna(inflow) else inflow
        outflow = 0 if pd.isna(outflow) else outflow

        df_plot = pd.DataFrame({
            "Type": ["Incoming", "Outgoing"],
            "Value": [inflow, outflow]
        })

        st.plotly_chart(px.bar(df_plot, x="Type", y="Value", template="plotly_dark"))

# ---------- NETWORK ----------
elif menu == "Network Graph":

    st.subheader("🌐 Wallet Network Visualization")

    st.info("👉 Each dot = Wallet | Each line = Transaction (link between wallets)")

    df = pd.read_sql(
        "SELECT from_address, to_address FROM eth_transactions LIMIT 100",
        conn
    )

    # Create Graph
    G = nx.Graph()

    for _, row in df.iterrows():
        sender = format_address(row['from_address'])
        receiver = format_address(row['to_address'])

        # 👉 ADD LINK (EDGE)
        G.add_edge(sender, receiver)

    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(10, 7))

    pos = nx.spring_layout(G, k=0.5)  # better spacing

    nx.draw(
        G,
        pos,
        ax=ax,
        with_labels=False,
        node_size=50,
        edge_color="gray",
        alpha=0.7
    )

    st.pyplot(fig)

    st.success(f"✔ Showing {len(G.nodes)} wallets and {len(G.edges)} transaction links")
# ---------- BENCHMARK ----------
elif menu == "Performance Benchmark":

    st.subheader("⚡ Database Query Performance")

    st.info("👉 This shows how fast the database responds to queries")

    val = st.slider("Select Minimum Transaction Value", 0, 100000, 1000)

    if st.button("Run Performance Test"):

        with st.spinner("Running query..."):

            start = time.time()

            pd.read_sql(
                f"SELECT * FROM eth_transactions WHERE value>{val}",
                conn
            )

            end = time.time()

        query_time = round(end - start, 4)

        st.success(f"⏱ Query Time: {query_time} seconds")

        # 👉 SIMPLE INTERPRETATION
        if query_time < 0.1:
            st.markdown("🟢 **Excellent Performance** (Very Fast)")
        elif query_time < 0.5:
            st.markdown("🟡 **Good Performance**")
        else:
            st.markdown("🔴 **Slow Query — Needs Optimization**")
# ---------- LIVE ----------
elif menu == "Live Transaction":

    st.subheader("💸 Live Transaction")

    wallets = pd.read_sql("SELECT address FROM wallets LIMIT 5000", conn)
    wl = wallets['address'].dropna().tolist()

    sender = st.selectbox("Sender", wl)
    receiver = st.selectbox("Receiver", wl)
    amount = st.number_input("Amount", value=10.0)

    if st.button("Execute"):

        if sender == receiver:
            st.error("Cannot send to same wallet")
        else:
            tx_hash = f"TX{random.randint(100000,999999)}"

            block = int(pd.read_sql(
                "SELECT MAX(block_number) FROM eth_transactions",
                conn
            ).iloc[0, 0]) + 1

            cur.execute(
                """
                INSERT INTO eth_transactions
                (tx_hash, from_address, to_address, value, tx_fee, block_number, tx_timestamp)
                VALUES(%s,%s,%s,%s,%s,%s,NOW())
                """,
                (tx_hash, sender, receiver, amount, 0.01, block)
            )

            conn.commit()
            st.success(f"Transaction Done: {tx_hash}")

# ---------- PRICE ----------
elif menu == "Price Analysis":

    st.subheader("📈 Price Analysis")

    df = pd.read_sql("SELECT * FROM crypto_prices", conn)
    st.plotly_chart(px.line(df, x="date", y="price", color="coin", template="plotly_dark"))

# ---------- PORTFOLIO (SHARED) ----------
elif menu == "Portfolio Analysis":

    st.subheader("💼 Sample Investment Portfolio")

    coins = ["bitcoin","aave","cardano","algorand","chainlink","binancecoin"]
    data = requests.get(
        f"https://api.coingecko.com/api/v3/simple/price?ids={','.join(coins)}&vs_currencies=usd"
    ).json()

    price_map = {k.upper(): v["usd"] for k,v in data.items()}

    df = pd.read_sql("SELECT * FROM portfolio", conn)

    if not df.empty:
        df['coin'] = df['coin'].str.upper()
        df['current_price'] = df['coin'].map(price_map)

        df['investment'] = df['quantity'] * df['buy_price']
        df['current_value'] = df['quantity'] * df['current_price']
        df['profit'] = df['current_value'] - df['investment']

        df['color'] = df['profit'].apply(lambda x: "Profit" if x >= 0 else "Loss")

        st.dataframe(df)

        st.plotly_chart(px.bar(
            df,
            x="coin",
            y="profit",
            color="color",
            color_discrete_map={"Profit": "green", "Loss": "red"},
            template="plotly_dark"
        ))

# ---------- TOP ----------
elif menu == "Top Coins":

    st.subheader("🏆 Top Coins")

    df = pd.read_sql(
        "SELECT symbol as coin, price FROM crypto_market ORDER BY price DESC LIMIT 5",
        conn
    )

    st.dataframe(df)
    st.plotly_chart(px.bar(df, x="coin", y="price", template="plotly_dark"))