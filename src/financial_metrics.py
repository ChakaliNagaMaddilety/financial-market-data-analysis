"""All returns are decimal fractions; volatility uses sample SD."""
import numpy as np
import pandas as pd

def daily_returns(prices):
    return prices.pct_change(fill_method=None)

def moving_average(prices, window):
    return prices.rolling(window, min_periods=window).mean()

def rolling_volatility(returns, window=20):
    return returns.rolling(window, min_periods=window).std(ddof=1)*np.sqrt(252)

def enrich(df):
    out = df.copy()
    p = out['Adj Close']
    out['Return'] = daily_returns(p)
    out['Cumulative'] = p/p.iloc[0]-1
    for n in (20,50):
        out[f'MA{n}'] = moving_average(p,n)
    out['VolumeMA20'] = moving_average(out.Volume,20)
    out['Volatility'] = rolling_volatility(out.Return)
    return out

def summarize(frames):
    rows = {}
    for s,d in frames.items():
        p,r = d['Adj Close'],d.Return
        rows[s] = dict(observations=len(d),mean_return=r.mean(),median_return=r.median(),return_sd=r.std(ddof=1),annual_volatility=r.std(ddof=1)*np.sqrt(252),cumulative_return=d.Cumulative.iloc[-1],average_volume=d.Volume.mean(),min_price=p.min(),max_price=p.max(),mean_price=p.mean(),median_price=p.median(),price_sd=p.std(ddof=1))
    return pd.DataFrame.from_dict(rows,orient='index').rename_axis('Symbol')

def aligned_returns(frames):
    prices = pd.concat({s:d['Adj Close'] for s,d in frames.items()},axis=1,join='inner').dropna()
    return prices.pct_change(fill_method=None).dropna()
