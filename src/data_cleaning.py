"""Validate OHLCV observations without inventing missing prices."""
import numpy as np
import pandas as pd

COLUMNS = ['Open','High','Low','Close','Adj Close','Volume']

def clean_data(frame):
    df = frame.copy()
    if 'Date' in df.columns:
        df = df.set_index('Date')
    df.index = pd.to_datetime(df.index, errors='coerce', utc=True).tz_convert(None).normalize()
    df.index.name = 'Date'
    df = df.loc[~df.index.isna(), COLUMNS].apply(pd.to_numeric, errors='coerce')
    df = df.replace([np.inf,-np.inf], np.nan).dropna()
    df = df.loc[(df[COLUMNS[:-1]] > 0).all(axis=1) & (df.Volume >= 0)]
    df = df.loc[(df.High >= df[['Open','Close','Low']].max(axis=1)) & (df.Low <= df[['Open','Close']].min(axis=1))]
    df = df.loc[~df.index.duplicated(keep='last')].sort_index()
    if df.empty:
        raise ValueError('No valid observations remain')
    return df
