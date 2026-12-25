import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sqlalchemy import create_engine

engine = create_engine(
    "postgresql+psycopg2://postgres:Your_Password@localhost:5432/market_analytics"
)
df = pd.read_sql("SELECT * FROM live_stock_data", con=engine)

# Price Volatility / Distribution Chart
plt.figure(figsize=(10, 5))
sns.boxplot(x="ticker", y="price_change_pct",hue="ticker", data=df, palette="Set2", legend=False)
plt.title("Intraday Price Change % Distribution by Asset")
plt.savefig("volatility_analysis.png")
print("Chart saved!")
