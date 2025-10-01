import sys, subprocess, importlib, pandas as pd
def ensure(p): 
    try: importlib.import_module(p)
    except ImportError: subprocess.check_call([sys.executable, "-m", "pip", "install", "--quiet", p])
ensure("yfinance"); ensure("openpyxl")

import yfinance as yf
from pandas import to_datetime, Timedelta

ticker = "^GSPC"
start_date = "2024-07-19"
end_inclusive = "2025-09-26"
end_exclusive = (to_datetime(end_inclusive) + Timedelta(days=1)).strftime("%Y-%m-%d")

df = yf.download(ticker, start=start_date, end=end_exclusive, interval="1d", auto_adjust=False, progress=False)
out = df[["Close"]].rename(columns={"Close": "SP500_Close"}).dropna().reset_index().rename(columns={"Date": "Date"})
out["Date"] = to_datetime(out["Date"]).dt.date

csv_name = "SP500_points_2024-07-19_2025-09-26.csv"
xlsx_name = "SP500_points_2024-07-19_2025-09-26.xlsx"
out.to_csv(csv_name, index=False, sep=";")
out.to_excel(xlsx_name, index=False)
print(csv_name)
print(xlsx_name)
