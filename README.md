📈 Real-Time Market Analytics & ETL Pipeline

An end-to-end automated real-time data analytics pipeline that extracts live intraday market data, stores historical snapshots in PostgreSQL, performs exploratory volatility analysis in Python, and visualizes live market metrics in Power BI using DirectQuery.

🏗️ Project Architecture

Yahoo Finance API (yfinance) ➔ Python ETL Script ➔ PostgreSQL (market_analytics) ➔ Power BI (DirectQuery + Auto Page Refresh)

📊 Dashboard Preview


🛠️ Tech Stack & Tools

• Data Extraction & Automation: Python (yfinance, pandas, psycopg2 / sqlalchemy)
• Database Management: PostgreSQL (live_stock_data relational schema)
• Exploratory Data Analysis (EDA): Seaborn, Matplotlib
• Business Intelligence & Visualization: Power BI Desktop (DirectQuery, Custom DAX Measures, Conditional Formatting, Custom JSON Dark Theme)

🚀 Key Features & Business Impact

1. Automated 1-Minute ETL Pipeline: Continuously fetches intraday OHLCV (Open, High, Low, Close, Volume) data and calculates real-time percentage changes across Indian equities (RELIANCE.NS, TCS.NS, INFY.NS, HDFCBANK.NS) and Cryptocurrency (BTC-USD).
2. Live DirectQuery Reporting: Configured Power BI with DirectQuery and Auto Page Refresh to reflect database updates in real time without manual reloads.
3. Custom DAX KPIs: Built dynamic measures for Latest Price, Intraday Volatility, Average Change %, and Market Status (Bullish/Bearish).
4. Scale Distortion Handling: Used single-select asset slicers alongside percentage-based comparisons to accurately compare high-value crypto assets against Indian equities.

⚙️ How to Run Locally

1. Setup PostgreSQL: Run schema.sql to create the market_analytics database and live_stock_data table.
2. Install Dependencies:bash
pip install yfinance pandas sqlalchemy psycopg2-binary seaborn matplotlib
Use code with caution.
3. Run Live Pipeline: Update your PostgreSQL credentials in etl_pipeline.py and run:bash
python etl_pipeline.py
Use code with caution.
4. Open Dashboard: Launch Market_Analytics_Dashboard.pbix in Power BI Desktop and connect to localhost:5432.
