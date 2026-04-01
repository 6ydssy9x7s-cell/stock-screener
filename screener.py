import pandas as pd
import yfinance as yf
from datetime import datetime

def score_stock(info):
    score = 0

    pe = info.get("trailingPE")
    pb = info.get("priceToBook")
    roe = info.get("returnOnEquity")

    if pe and pe < 20:
        score += 10
    if pb and pb < 3:
        score += 10
    if roe and roe > 0.15:
        score += 10

    return score


def get_sp500():
    url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"
    return pd.read_html(url)[0]['Symbol'].tolist()[:100]


results = []

for ticker in get_sp500():
    try:
        info = yf.Ticker(ticker).info
        score = score_stock(info)

        results.append({
            "Ticker": ticker,
            "Score": score,
            "PE": info.get("trailingPE")
        })
    except:
        continue

df = pd.DataFrame(results)
df = df.sort_values(by="Score", ascending=False)

top10 = df.head(10)

filename = f"top10_{datetime.today().date()}.csv"
top10.to_csv(filename, index=False)

print(top10)
