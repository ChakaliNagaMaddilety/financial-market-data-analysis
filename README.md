# Financial Market Data Analysis Using Python

A reproducible quantitative research pipeline for historical equity prices, returns, risk and cross-stock comparisons. Built as an engineering portfolio project, not a trading signal or investment recommendation.

**Verification status:** the offline pipeline and notebook were executed using deterministic synthetic sample data. Yahoo Finance network access and yfinance installation were unavailable in the verification environment. All charts in this README are synthetic, not actual AAPL, MSFT or GOOGL history. Run the live command below to obtain genuine observations and regenerate findings.

## Problem and objectives
Raw market observations require validation, consistent return calculations and transparent risk measurement before comparison. This project collects OHLCV data, cleans records, computes descriptive statistics, visualizes market behaviour and generates interpretations directly from computed results. Default symbols: AAPL, MSFT, GOOGL; default period: January 2021 through December 2024.

## Technology
Python, Pandas, NumPy, Matplotlib, Seaborn, yfinance, Jupyter, pytest and Git. Streamlit is optional.

## Repository layout
```text
data/                 # Clean CSV files (sample included)
notebooks/            # Executed analysis notebook
src/
  data_collection.py  # Retrieval, retry and synthetic fixture
  data_cleaning.py    # Schema and observation validation
  financial_metrics.py # Returns, risk and descriptive statistics
  visualization.py    # Eight charts
  analysis.py         # Computed interpretation
results/sample/       # Verified demonstration outputs
tests/               # Unit tests
app.py                # Optional dashboard
main.py               # CLI entry point
requirements.txt
```

## Installation and execution
Use Python 3.10–3.12 recommended. From the repository root:
```bash
python -m venv .venv
```
Activate using `.venv\Scripts\activate` (Windows Command Prompt) or `source .venv/bin/activate` (macOS/Linux).
```bash
python -m pip install -r requirements.txt
python main.py
python main.py --sample
python main.py --symbols AAPL MSFT GOOGL --start 2021-01-01 --end 2025-01-01
python -m pytest -q
jupyter notebook notebooks/financial_market_analysis.ipynb
```
The live command requires Internet access; if unavailable, run `--sample` explicitly. No silent mixing of simulated and historical data occurs. Set `SAMPLE = False` in the notebook for live execution. The end date is exclusive. The first symbol is the primary stock. The analysis requires at least 51 valid observations per stock and overlapping dates.

Optional dashboard (not runtime-tested in the offline environment):
```bash
python -m pip install streamlit
streamlit run app.py
```

## Data source and preparation
Yahoo Finance via yfinance `Ticker.history(auto_adjust=False)` supplies Date, Open, High, Low, Close, Adj Close and Volume. Network failures are retried three times and ultimately raise a descriptive exception. Prices and volume are converted to numeric values; invalid dates, nonfinite and missing required fields, nonpositive prices, negative volumes and inconsistent OHLC observations are removed. The last valid duplicate date is retained; records are sorted ascending. Missing observations are not filled or invented. Adjusted close is used for performance calculations to account for corporate actions according to the provider's methodology. Volume is reported in shares. Sample observations are deterministic simulated weekdays (including exchange holidays), not a market calendar or realistic corporate-action dataset.

## Financial formulas and statistical methodology
Let P(t) be adjusted close, V(t) volume, r(t) daily return, n valid observations and w the rolling window.

| Metric | Calculation | Purpose |
|---|---|---|
| Daily return | P(t)/P(t-1) - 1 | Relative price change |
| Average return | sum(r)/n | Arithmetic mean observed return |
| Cumulative return | P(t)/P(0) - 1 | Compounded growth since start |
| MA20 / MA50 | mean of last 20 / 50 prices | Smooth short- and medium-window prices |
| Volume / mean volume | V(t), sum(V)/n | Describe trading activity |
| Return SD | sqrt(sum((r-mean(r))²)/(n-1)) | Dispersion of returns |
| Annualized historical volatility | sample SD × sqrt(252) | Conventional annualized risk estimate |
| Rolling volatility | 20-return sample SD × sqrt(252) | Track changing dispersion |
| Price min, max, mean, median, SD | Descriptive statistics of adjusted close | Price range, central tendency and dispersion |
| Pearson correlation | covariance(rA,rB)/(SD(rA) × SD(rB)) | Linear co-movement |

Returns are stored as fractions and plotted as percentages. First return and incomplete rolling windows remain missing. The 252-session annualization convention assumes comparable return intervals; missing observations can cause multi-session returns. Comparisons align prices to the intersection of dates before computing returns and normalize each series to 100 at the common start. Individual summary returns may differ from common-date performance. Histograms characterize empirical distributions without assuming normality. Correlation does not establish causality.

## Visualizations — synthetic demonstration only

### 01 price
![Synthetic sample chart](results/sample/01_price.png)

### 02 moving averages
![Synthetic sample chart](results/sample/02_moving_averages.png)

### 03 returns
![Synthetic sample chart](results/sample/03_returns.png)

### 04 volume
![Synthetic sample chart](results/sample/04_volume.png)

### 05 distribution
![Synthetic sample chart](results/sample/05_distribution.png)

### 06 volatility
![Synthetic sample chart](results/sample/06_volatility.png)

### 07 comparison
![Synthetic sample chart](results/sample/07_comparison.png)

### 08 correlation
![Synthetic sample chart](results/sample/08_correlation.png)

## Sample output and key findings
The pipeline writes statistics.csv, correlation.csv, per-symbol metrics CSVs, analysis.md and eight high-resolution PNGs under `results/sample/` or `results/historical/`. The clean inputs are saved in the corresponding `data/` directory. Below are computed findings from the executed **synthetic** dataset only; they must not be represented as real market behaviour.

# Analysis — SYNTHETIC SAMPLE — not market data

AAPL: 1043 observations from 2021-01-01 to 2024-12-31.

1. Adjusted close: 100.36 to 117.79; range 87.80–169.26.
2. Moving averages: final 20-session and 50-session values are 116.33 and 116.95; these smooth prices, not forecasts.
3. Returns: largest observed rise 4.76% on 2022-04-08; largest fall -4.93% on 2021-06-03. No causal attribution is made.
4. Volume: mean 35,508,983 shares; peak 69,998,998 on 2022-08-26.
5. Distribution: mean 0.028%, median -0.007%, sample SD 1.596%; 49.7% of returns positive.
6. Volatility: full-period annualized SD 25.34%.
   Rolling volatility peaked at 36.69% on 2021-08-10.
7. Common-date cumulative returns: AAPL: 17.36%, MSFT: -25.73%, GOOGL: 26.54%.
8. Pearson correlations with primary: MSFT: 0.537, GOOGL: 0.568. Correlation does not establish causation.

Historical or simulated observations are not predictions. Missing sessions are not imputed; returns can span gaps.

## Tests and verification
`python -m pytest -q` verifies known returns, moving averages, sample-standard-deviation annualization, cumulative returns, date alignment, missing data, duplicate dates and invalid values. Eight tests passed in the verification environment; the notebook was executed and all eight images generated. Live download, fresh dependency installation and Streamlit execution could not be verified offline. The sample results are retained for reproducibility; actual historical data and its derived outputs are ignored by Git by default.

## Limitations and future improvements
Historical results are descriptive, not predictions. Provider adjustments and data quality may vary; exchange-calendar gaps are not explicitly checked. The project does not account for transaction costs, liquidity constraints or execution, and does not implement a trading strategy. Future work: exchange-calendar validation, drawdown and risk-adjusted performance, benchmark comparisons, CI and provider caching. Synthetic data is solely for pipeline verification.

## License
MIT (code only; external data remains subject to provider terms).
