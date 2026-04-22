# Crypto Intelligence Dashboard

## 1. Introduction

The Crypto Intelligence Dashboard is a full-stack data analytics application developed to analyze and visualize cryptocurrency transaction data and market information. The system integrates database management, data processing, and interactive visualization to provide meaningful insights from large-scale blockchain datasets.

This project demonstrates the practical application of database systems, data analytics, and visualization techniques in the domain of cryptocurrency.

---

## 2. Objective

The primary objectives of this project are:

- To transform raw blockchain transaction data into structured and usable information
- To enable efficient querying and analysis of large datasets
- To provide an intuitive interface for exploring cryptocurrency data
- To visualize transaction patterns and financial insights
- To demonstrate real-world integration of databases, APIs, and analytics tools

---

## 3. System Overview

The system is designed as a data analytics platform with the following components:

- A backend database (MySQL) for storing structured data
- A processing layer (Python, Pandas) for data manipulation
- A frontend interface (Streamlit) for user interaction
- Visualization modules (Plotly, Matplotlib, NetworkX) for graphical representation
- External API integration (CoinGecko) for real-time price data

---

## 4. Features

### 4.1 Transaction Explorer
Allows users to view and filter Ethereum transaction data based on transaction value. The feature includes statistical visualizations such as histograms and scatter plots to understand transaction distribution.

### 4.2 Transaction Search
Enables searching of transactions using:
- Transaction hash
- Sender wallet address
- Receiver wallet address

This feature supports efficient lookup of specific blockchain records.

### 4.3 Wallet Analytics
Computes the total incoming and outgoing transaction values for a given wallet address. The results are presented in a comparative visual format to aid interpretation.

### 4.4 Network Graph
Represents wallet interactions using graph structures:
- Nodes represent wallet addresses
- Edges represent transactions between wallets

This visualization helps in understanding connectivity and relationships within the network.

### 4.5 Performance Benchmark
Measures the execution time of database queries. This feature is used to evaluate database performance and efficiency under different filtering conditions.

### 4.6 Live Transaction Simulator
Simulates the insertion of new transactions into the database. It generates transaction identifiers and assigns block numbers dynamically, enabling demonstration of real-time data updates.

### 4.7 Price Analysis
Displays time-series data of cryptocurrency prices. Users can observe trends and compare multiple coins using line charts.

### 4.8 Portfolio Analysis
Provides analysis of a sample investment portfolio:
- Calculates total investment
- Determines current market value using real-time API data
- Computes profit or loss

Includes comparative visualizations for financial analysis.

### 4.9 Top Coins
Displays the top-performing cryptocurrencies based on price using structured queries and visual representation.

---

## 5. Technology Stack

| Component          | Technology Used       |
|------------------|----------------------|
| Programming       | Python               |
| Frontend          | Streamlit            |
| Database          | MySQL                |
| Data Processing   | Pandas               |
| Visualization     | Plotly, Matplotlib   |
| Graph Processing  | NetworkX             |
| API Integration   | CoinGecko API        |

---

## 6. Database Design

The system uses a relational database with the following tables:

- eth_transactions: Stores transaction-level data
- wallets: Stores unique wallet addresses
- crypto_market: Stores cryptocurrency market data
- crypto_prices: Stores historical price data
- portfolio: Stores investment details

The design ensures normalization and efficient querying.

---

## 7. Data Processing

Data is imported from multiple CSV datasets and processed using Python. Key operations include:

- Data cleaning (handling missing values, formatting)
- Conversion of textual financial data into numeric format
- Aggregation and transformation using Pandas
- Bulk insertion into MySQL for performance optimization

---

## 8. Visualization Techniques

The project uses multiple visualization approaches:

- Histogram: To analyze distribution of transaction values
- Scatter Plot: To observe transaction patterns
- Bar Chart: For comparison of financial metrics
- Line Chart: For time-series price analysis
- Graph Visualization: For network relationships between wallets

These visualizations enhance interpretability of complex data.

---

## 9. System Workflow

1. Data is imported from CSV datasets
2. Data is cleaned and transformed using Python
3. Processed data is stored in MySQL database
4. Streamlit application queries the database
5. Data is visualized using Plotly and NetworkX
6. Real-time data is fetched via API for portfolio analysis

---

## 10. Installation and Setup

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt# update
