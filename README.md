# Gold Gram Price Prediction (EGP)

A time-series forecasting project that estimates the **next day's 24K gold price per gram in Egyptian pounds (EGP)** using historical international gold prices (XAU/USD) and the USD/EGP exchange rate.

The project explores the relationship between currency and gold prices, builds a prepared daily dataset, and compares an LSTM model with a Random Forest model and a simple Naive baseline.

## Project at a glance

- **Prediction target:** next-day percentage return of the 24K gold gram price, converted back to EGP.
- **Market inputs:** XAU/USD and USD/EGP daily historical prices.
- **Input window:** previous 30 days.
- **Time-series split:** chronological 70% training, 15% validation, 15% test.
- **Models:** LSTM and Random Forest.
- **Baseline:** Naive forecast, where tomorrow's price is assumed to equal today's price.

## Repository structure

```text
Gold-Gram-Price-Prediction/
├── Data/
│   ├── USD_EGP_Historical_Data.csv
│   ├── gold_prices.csv
│   ├── df.csv
│   ├── merged.csv
│   ├── usd.csv
│   ├── gold.csv
│   ├── Inflation.csv
│   └── README.md
├── notebooks/
│   ├── 01_Data_Analysis_and_Random_Forest.ipynb
│   └── 02_LSTM_Random_Forest_Comparison.ipynb
├── scripts/
│   └── fetch_gold_data.py
├── models/                 # trained model output is generated locally
├── presentation/
│   └── Gold_Gram_Price_Prediction_Presentation.pptx
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Data and price calculation

The main modeling data is built by joining daily USD/EGP exchange-rate data with daily international gold-price data using the `Date` column.

The 24K gold price per gram in EGP is calculated as:

```text
Gold price per gram (EGP) = XAU/USD × USD/EGP ÷ 31.1035
```

`31.1035` is the number of grams in one troy ounce.

### Main data files

| File | Description |
|---|---|
| `USD_EGP_Historical_Data.csv` | Historical USD/EGP exchange-rate data. |
| `gold_prices.csv` | Daily international gold OHLC data (open, high, low, close). |
| `df.csv` | Joined daily exchange-rate and international gold-price data used by the modeling notebook. |
| `merged.csv` | Additional merged local/global gold and market data used for exploratory visualizations. |
| `usd.csv`, `gold.csv` | Supporting historical currency and gold datasets. |
| `Inflation.csv` | Supporting inflation dataset; not required by the two main modeling notebooks. |

## Notebooks

### 1. `01_Data_Analysis_and_Random_Forest.ipynb`

This notebook:
- Loads and joins the USD/EGP and XAU/USD datasets by date.
- Saves the prepared joined data to `Data/df.csv`.
- Explores price trends and relationships through visualizations.
- Trains a Random Forest regression model using `usd_price` to predict `gram_Price`.
- Evaluates the model using MAE, MSE, RMSE, R², and MAPE.

This notebook is an exploratory analysis and an initial Random Forest experiment. Its random train/test split and input setup are different from the chronological, multi-feature comparison in the second notebook.

### 2. `02_LSTM_Random_Forest_Comparison.ipynb`

This is the main time-series modeling notebook. It:
- Loads `Data/df.csv` and reconstructs the 24K gram price in EGP.
- Engineers five daily features:
  - `usd_ret`
  - `gold_ret`
  - `gram_ret`
  - `gold_range`
  - `usd_range`
- Uses the previous **30 days** of features to predict the next day's gram-price return.
- Splits the data chronologically into 70% training, 15% validation, and 15% testing.
- Fits the `StandardScaler` objects on the training period only to avoid leaking information from validation and test periods.
- Trains an LSTM network with two LSTM layers (64 and 32 units), Dropout, and Dense layers.
- Compares LSTM and Random Forest on the same test sequences and compares both with a Naive baseline.
- Reports MAE, RMSE, MAPE, R², and direction accuracy for the LSTM.

## Methodology

1. **Data preparation:** align exchange-rate and international gold-price observations by date.
2. **Feature engineering:** calculate daily percentage changes and normalized daily price ranges.
3. **Sequence creation:** create rolling 30-day input windows.
4. **Chronological splitting:** keep the time order intact to reflect forecasting on future observations.
5. **Scaling:** fit feature and target scalers using training data only.
6. **Model training:** train the LSTM and Random Forest using the same training sequences.
7. **Evaluation:** compare predictions on the same held-out test period against actual prices and a Naive baseline.

## Setup

Run the following commands from the **repository root**.

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Launch Jupyter

```bash
jupyter notebook
```

Open the notebooks in the `notebooks/` folder and run the cells in order.

> The notebooks use relative paths such as `Data/df.csv`. Start Jupyter from the repository root, not from inside the `notebooks/` folder.

## Optional: fetch updated international gold data

The script `scripts/fetch_gold_data.py` retrieves daily XAU/USD data from Polygon.

1. Copy `.env.example` to a new file named `.env`.
2. Add your own Polygon API key to `.env`:

```text
POLYGON_API_KEY=your_polygon_api_key_here
```

3. Run:

```bash
python scripts/fetch_gold_data.py
```

The downloaded data is saved as `Data/gold_prices_api.csv`.

**Security:** Never commit `.env` or paste API keys into notebooks or Python scripts. The `.gitignore` file excludes `.env` from Git.

## Results

Run `02_LSTM_Random_Forest_Comparison.ipynb` to generate the evaluation table and plots for LSTM, Random Forest, and the Naive baseline. Results are intentionally not hard-coded here because they should correspond to the exact data and model run represented by the notebook.

## Limitations

- The model uses historical market data; unexpected economic or geopolitical events can cause future prices to behave differently.
- Forecast quality depends on the date range, data quality, feature engineering, and training configuration.
- A good test score does not guarantee future profitability or reliable trading decisions.
- The project is for educational and research purposes only, not financial advice.

## Future improvements

- Add more economic indicators after validating their availability and data quality.
- Evaluate additional forecasting approaches and tune hyperparameters using validation data.
- Add walk-forward validation to test stability across multiple time periods.
- Package the preprocessing and prediction steps into a reproducible inference script.

## License

No license has been added yet. If you plan to make the repository public and allow reuse, choose and add an appropriate open-source license.
