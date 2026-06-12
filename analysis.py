import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =========================
# LOAD DATA
# =========================

trades = pd.read_csv("historical_data.csv")
sentiment = pd.read_csv("fear_greed_index.csv")

print("Trades Shape:", trades.shape)
print("Sentiment Shape:", sentiment.shape)

print("\nTrade Columns:")
print(trades.columns.tolist())

print("\nSentiment Columns:")
print(sentiment.columns.tolist())

# =========================
# FIND DATE/TIME COLUMN
# =========================

possible_time_cols = [
    "time", "Time", "timestamp", "Timestamp",
    "date", "Date"
]

time_col = None

for col in possible_time_cols:
    if col in trades.columns:
        time_col = col
        break

if time_col is None:
    print("\nERROR: No date/time column found.")
    print("Available columns:")
    print(trades.columns.tolist())
    exit()

print(f"\nUsing time column: {time_col}")

trades[time_col] = pd.to_datetime(
    trades[time_col],
    errors="coerce"
)

trades["Date"] = trades[time_col].dt.date

# =========================
# FEAR GREED CLEANING
# =========================

sentiment.columns = sentiment.columns.str.strip()

if "Classification" in sentiment.columns:
    sentiment.rename(
        columns={"Classification": "Sentiment"},
        inplace=True
    )

if "classification" in sentiment.columns:
    sentiment.rename(
        columns={"classification": "Sentiment"},
        inplace=True
    )

possible_sentiment_date_cols = [
    "Date", "date", "timestamp", "Timestamp"
]

sentiment_date_col = None
for col in possible_sentiment_date_cols:
    if col in sentiment.columns:
        sentiment_date_col = col
        break

if sentiment_date_col is None:
    print("\nERROR: No date column found in sentiment data.")
    print("Available columns:")
    print(sentiment.columns.tolist())
    exit()

sentiment["Date"] = pd.to_datetime(
    sentiment[sentiment_date_col],
    errors="coerce"
).dt.date

if "Sentiment" not in sentiment.columns:
    print("\nERROR: No sentiment classification column found.")
    print("Available columns:")
    print(sentiment.columns.tolist())
    exit()

# =========================
# MERGE
# =========================

merged = pd.merge(
    trades,
    sentiment[["Date", "Sentiment"]],
    on="Date",
    how="left"
)

print("\nMerged Shape:", merged.shape)
print("Missing sentiment rows:", merged["Sentiment"].isna().sum())

if merged["Sentiment"].isna().all():
    print("\nWARNING: No sentiment values matched any trade dates.")
    print("Trade date range:", trades["Date"].min(), "to", trades["Date"].max())
    print("Sentiment date range:", sentiment["Date"].min(), "to", sentiment["Date"].max())
    merged["Sentiment"] = "Unknown"
else:
    merged["Sentiment"] = merged["Sentiment"].fillna("Unknown")

# =========================
# FIND PNL COLUMN
# =========================

possible_pnl_cols = [
    "Closed PnL",
    "closedPnL",
    "ClosedPnL",
    "closed_pnl",
    "pnl",
    "PnL"
]

pnl_col = None

for col in possible_pnl_cols:
    if col in merged.columns:
        pnl_col = col
        break

# fallback: match any column name containing pnl or profit
if pnl_col is None:
    for col in merged.columns:
        if col.lower().replace(" ", "") in {"pnl", "closedpnl", "profit"}:
            pnl_col = col
            break

if pnl_col is None:
    print("\nERROR: No PnL column found.")
    print(merged.columns.tolist())
    exit()

print("Using PnL column:", pnl_col)

merged[pnl_col] = pd.to_numeric(
    merged[pnl_col],
    errors="coerce"
)

# =========================
# SUMMARY
# =========================

summary = merged.groupby("Sentiment").agg(
    Trades=(pnl_col, "count"),
    Average_PnL=(pnl_col, "mean"),
    Total_PnL=(pnl_col, "sum")
)

print("\nSummary:")
print(summary)

summary.to_csv("sentiment_summary.csv")

# =========================
# WIN RATE
# =========================

merged["Win"] = merged[pnl_col] > 0

win_rate = (
    merged.groupby("Sentiment")["Win"]
    .mean() * 100
)

print("\nWin Rate:")
print(win_rate)

# =========================
# CHART 1
# =========================

if summary.empty:
    print("\nNo summary data available to plot. Exiting without charts.")
else:
    plt.figure(figsize=(8,5))
    summary["Average_PnL"].plot(kind="bar")
    plt.title("Average PnL by Sentiment")
    plt.tight_layout()
    plt.savefig("avg_pnl_sentiment.png")
    plt.close()

    # =========================
    # CHART 2
    # =========================

    plt.figure(figsize=(8,5))
    summary["Total_PnL"].plot(kind="bar")
    plt.title("Total PnL by Sentiment")
    plt.tight_layout()
    plt.savefig("total_pnl_sentiment.png")
    plt.close()

    # =========================
    # CHART 3
    # =========================

    plt.figure(figsize=(8,5))
    win_rate.plot(kind="bar")
    plt.title("Win Rate by Sentiment")
    plt.ylabel("Win Rate %")
    plt.tight_layout()
    plt.savefig("winrate_sentiment.png")
    plt.close()

plt.title("Average PnL by Sentiment")
plt.tight_layout()

plt.savefig("avg_pnl_sentiment.png")
plt.close()

# =========================
# CHART 2
# =========================

plt.figure(figsize=(8,5))

summary["Total_PnL"].plot(
    kind="bar"
)

plt.title("Total PnL by Sentiment")
plt.tight_layout()

plt.savefig("total_pnl_sentiment.png")
plt.close()

# =========================
# CHART 3
# =========================

plt.figure(figsize=(8,5))

win_rate.plot(kind="bar")

plt.title("Win Rate by Sentiment")
plt.ylabel("Win Rate %")
plt.tight_layout()

plt.savefig("winrate_sentiment.png")
plt.close()

print("\nAnalysis Completed Successfully!")
print("Files generated:")
print("- sentiment_summary.csv")
print("- avg_pnl_sentiment.png")
print("- total_pnl_sentiment.png")
print("- winrate_sentiment.png")