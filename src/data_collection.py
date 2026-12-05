"""Yahoo Finance retrieval and explicitly synthetic offline fixture."""
import time
import numpy as np
import pandas as pd
from .data_cleaning import clean_data

def download(symbol, start, end):
    try:
        import yfinance as yf
    except ImportError as exc:
        raise RuntimeError('Install yfinance or run with --sample') from exc
    for attempt in range(3):
        try:
            df = yf.Ticker(symbol).history(start=start, end=end, auto_adjust=False, raise_errors=True, timeout=15)
            if df.empty:
                raise ValueError(f'No data for {symbol}')
            df.index = df.index.tz_localize(None) if df.index.tz is not None else df.index
            return df
        except Exception as exc:
            if attempt == 2:
                raise RuntimeError(f'Download failed for {symbol}: {exc}') from exc
            time.sleep(2 ** attempt)

def sample_data(symbol, start, end):
    """Deterministic simulated weekday observations, NOT exchange data."""
    dates = pd.bdate_range(start, pd.Timestamp(end)-pd.Timedelta(days=1))
    rng = np.random.default_rng(sum((i+1)*ord(c) for i,c in enumerate(symbol)))
    common = np.random.default_rng(42).normal(0.0003, .012, len(dates))
    close = 100*np.exp(np.cumsum(common + rng.normal(.0001,.011,len(dates))))
    op = close*np.exp(rng.normal(0,.004,len(dates)))
    return pd.DataFrame({'Open':op,'High':np.maximum(op,close)*1.008,'Low':np.minimum(op,close)*.992,'Close':close,'Adj Close':close,'Volume':rng.integers(1000000,70000000,len(dates))},index=dates)

def collect(symbols,start,end,directory,sample=False):
    directory.mkdir(parents=True,exist_ok=True)
    frames = {}
    for symbol in symbols:
        raw = sample_data(symbol,start,end) if sample else download(symbol,start,end)
        print(f'{symbol}: {len(raw)} raw rows; {raw.isna().sum().sum()} missing cells; {raw.index.duplicated().sum()} duplicate dates')
        df = clean_data(raw)
        df.to_csv(directory/f'{symbol}.csv')
        frames[symbol] = df
    return frames
