# Bitcoin Market Sentiment vs Trader Performance Analysis

## Overview

This project analyzes the relationship between Bitcoin market sentiment (Fear & Greed Index) and trader performance using historical trading data from Hyperliquid.

The objective is to identify patterns between market sentiment and trading outcomes to generate insights that can help improve trading strategies.

---

## Datasets

### 1. Bitcoin Fear & Greed Index
Contains daily market sentiment classifications.

Columns:
- Date
- Classification (Fear, Greed, Extreme Fear, Extreme Greed, Neutral)

### 2. Historical Trader Data (Hyperliquid)
Contains trader execution information.

Columns include:
- Account
- Symbol
- Execution Price
- Size
- Side
- Time/Timestamp
- Leverage
- ClosedPnL
- Event
- Start Position

---

## Project Structure

```
Primetrade_Assignment/
│
├── historical_data.csv
├── fear_greed_index.csv
├── analysis.py
├── sentiment_summary.csv
├── avg_pnl_sentiment.png
├── total_pnl_sentiment.png
├── winrate_sentiment.png
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone <your-github-repository-url>
cd Primetrade_Assignment
```

Install dependencies:

```bash
pip install pandas matplotlib seaborn
```

---

## Running the Analysis

Execute:

```bash
python analysis.py
```

The script will:

1. Load both datasets
2. Clean and preprocess data
3. Merge trader data with sentiment data
4. Calculate sentiment-wise profitability
5. Compute win rates
6. Generate visualizations
7. Export summary results

---

## Methodology

### Data Preprocessing

- Converted timestamps into date format
- Cleaned missing values
- Standardized sentiment labels
- Merged datasets on date

### Metrics Evaluated

#### Profitability Metrics

- Average PnL
- Total PnL
- Number of Trades

#### Performance Metrics

- Win Rate
- Sentiment-wise Performance
- Trade Distribution

---

## Key Insights

### 1. Greed Market Conditions

- Highest average profit per trade
- Strong trader performance
- Increased market participation

### 2. Fear Market Conditions

- Largest number of trades
- Highest cumulative PnL
- Increased trading activity during volatility

### 3. Extreme Greed

- Highest win rate
- More consistent profitable trades

### 4. Neutral Market

- Lowest profitability
- Lowest trading efficiency

---

## Visualizations

### Average PnL by Sentiment

Shows profitability under different market sentiment conditions.

### Total PnL by Sentiment

Shows cumulative profits generated during each sentiment phase.

### Win Rate by Sentiment

Compares successful trade percentages across sentiments.

---

## Business Recommendations

### Strategy 1

Increase exposure during strong Greed periods where average profitability is highest.

### Strategy 2

Apply tighter risk management during Neutral markets due to lower win rates.

### Strategy 3

Use Fear periods for volatility-based opportunities while maintaining disciplined position sizing.

### Strategy 4

Incorporate sentiment indicators into trade entry and exit decisions.

---

## Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn

---

## Conclusion

The analysis demonstrates a measurable relationship between market sentiment and trader performance. Sentiment-driven market conditions influence profitability, win rates, and trading activity, suggesting that sentiment indicators can be valuable inputs for trading strategy development.

---



Kushi A

B.E. Artificial Intelligence & Data Science
