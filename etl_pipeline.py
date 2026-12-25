import time
from datetime import datetime
import pandas as pd
from sqlalchemy import create_engine
import yfinance as yf

# 1. Database Connection (Apna username, password aur database name dalein)
engine = create_engine(
    "postgresql+psycopg2://postgres:Your_Password@localhost:5432/market_analytics"
)

# Top Indian aur Global Stocks/Crypto jinhe hum track karenge
tickers = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "BTC-USD"]


def fetch_and_store():
  records = []
  current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

  for ticker in tickers:
    stock = yf.Ticker(ticker)
    data = stock.history(period="1d", interval="1m")  # Live 1-minute data
    time.sleep(2)

    if not data.empty:
      latest = data.iloc[-1]
      open_p = data.iloc[0]["Open"]
      curr_p = latest["Close"]
      change_pct = ((curr_p - open_p) / open_p) * 100

      records.append({
          "ticker": ticker,
          "current_price": round(curr_p, 2),
          "open_price": round(open_p, 2),
          "high_price": round(latest["High"], 2),
          "low_price": round(latest["Low"], 2),
          "volume": int(latest["Volume"]),
          "price_change_pct": round(change_pct, 2),
          "recorded_at": current_time,
      })

  # Data ko SQL Database mein load karna
  df = pd.DataFrame(records)
  df.to_sql("live_stock_data", con=engine, if_exists="append", index=False)
  print(f"[{current_time}] Data successfully updated for {len(records)} assets!")


# Har 1 minute mein live data fetch karne ke liye loop
while True:
  try:
    fetch_and_store()
    time.sleep(60)  # 60 seconds wait karega
  except Exception as e:
    print("Error:", e)
    time.sleep(60)
