"""Generate interpretations from computed observations, not predictions."""
from .financial_metrics import summarize, aligned_returns

def interpret(frames, primary, source):
    d=frames[primary]; stats=summarize(frames); r=d.Return.dropna(); v=d.Volatility.dropna()
    lines=[f'# Analysis — {source}', '', f'{primary}: {len(d)} observations from {d.index.min():%Y-%m-%d} to {d.index.max():%Y-%m-%d}.', '',f'1. Adjusted close: {d["Adj Close"].iloc[0]:.2f} to {d["Adj Close"].iloc[-1]:.2f}; range {d["Adj Close"].min():.2f}–{d["Adj Close"].max():.2f}.',f'2. Moving averages: final 20-session and 50-session values are {d.MA20.iloc[-1]:.2f} and {d.MA50.iloc[-1]:.2f}; these smooth prices, not forecasts.',f'3. Returns: largest observed rise {r.max():.2%} on {r.idxmax():%Y-%m-%d}; largest fall {r.min():.2%} on {r.idxmin():%Y-%m-%d}. No causal attribution is made.',f'4. Volume: mean {d.Volume.mean():,.0f} shares; peak {d.Volume.max():,.0f} on {d.Volume.idxmax():%Y-%m-%d}.',f'5. Distribution: mean {r.mean():.3%}, median {r.median():.3%}, sample SD {r.std():.3%}; {(r>0).mean():.1%} of returns positive.',f'6. Volatility: full-period annualized SD {stats.loc[primary,"annual_volatility"]:.2%}.']
    if not v.empty: lines.append(f'   Rolling volatility peaked at {v.max():.2%} on {v.idxmax():%Y-%m-%d}.')
    aligned=aligned_returns(frames); growth=(1+aligned).prod()-1
    lines.append('7. Common-date cumulative returns: '+', '.join(f'{s}: {x:.2%}' for s,x in growth.items())+'.')
    corr=aligned.corr(); lines.append('8. Pearson correlations with primary: '+', '.join(f'{s}: {x:.3f}' for s,x in corr[primary].items() if s!=primary)+'. Correlation does not establish causation.')
    lines += ['', 'Historical or simulated observations are not predictions. Missing sessions are not imputed; returns can span gaps.']
    return '\n'.join(lines)+'\n'
