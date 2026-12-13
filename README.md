# Gold Gram Price Prediction

A time-series machine learning project that estimates the 24K gold gram price in Egyptian pounds (EGP) using global gold prices (XAU/USD) and the USD/EGP exchange rate.

## Project structure

```text
Gold-Gram-Price-Prediction/
├── Data/
│   ├── USD_EGP_Historical_Data.csv
│   ├── gold_prices.csv
│   ├── df.csv
│   ├── merged.csv
│   ├── usd.csv
│   ├── gold.csv
│   └── Inflation.csv
├── notebooks/
│   ├── 01_Data_Analysis_and_Random_Forest.ipynb
│   └── 02_LSTM_Random_Forest_Comparison.ipynb
├── scripts/
│   └── fetch_gold_data.py
├── models/                 # trained model is generated here; not committed
├── presentation/
│   └── Gold_Gram_Price_Prediction_Presentation.pptx
├── .env.example
├── .gitignore
└── requirements.txt
```

## Dataset and price calculation

The prepared dataset contains 534 daily observations. The 24K gram price in EGP is derived from the international gold price and the USD/EGP exchange rate:

`Gold gram price (EGP) = XAU/USD × USD/EGP ÷ 31.1035`

The troy ounce conversion factor is 31.1035 grams.

## Notebooks

1. **Data Analysis and Random Forest**: merges the exchange-rate and international gold-price data, explores trends and correlations, and evaluates a Random Forest regression model.
2. **LSTM and Random Forest Comparison**: creates time-series features and 30-day sequences, uses chronological train/validation/test splits, trains an LSTM, and compares it with Random Forest and a Naive baseline.

Run notebooks from the repository root so the relative `Data/` paths work.

## Setup

```bash
python -m venv venv
```

Windows:
```bash
venv\Scripts\activate
```

macOS/Linux:
```bash
source venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Start Jupyter:
```bash
jupyter notebook
```

## Optional: fetch updated gold data

Copy `.env.example` to `.env`, add your own Polygon API key, then run:

```bash
python scripts/fetch_gold_data.py
```

Keep `.env` private. It is excluded from Git by `.gitignore`.

## Notes

- The notebooks use historical data and are intended for educational and research purposes, not financial advice.
- Model results depend on the dataset, preprocessing, and training environment.
- The trained model file is generated locally and is not included in the repository.
