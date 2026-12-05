"""Command-line analysis pipeline."""
import argparse
from pathlib import Path
import re
import pandas as pd
from src.data_collection import collect
from src.financial_metrics import enrich,summarize,aligned_returns
from src.visualization import plot_all
from src.analysis import interpret
ROOT=Path(__file__).resolve().parent

def run(symbols=('AAPL','MSFT','GOOGL'),start='2021-01-01',end='2025-01-01',sample=False,root=ROOT):
    symbols=list(dict.fromkeys(s.upper() for s in symbols))
    if not symbols or any(not re.fullmatch(r'[A-Z0-9.^=-]+',s) for s in symbols): raise ValueError('Invalid symbols')
    if pd.Timestamp(start)>=pd.Timestamp(end): raise ValueError('End must follow start (exclusive)')
    mode='sample' if sample else 'historical'; source='SYNTHETIC SAMPLE — not market data' if sample else 'Yahoo Finance historical data'
    data=Path(root)/'data'/mode; results=Path(root)/'results'/mode
    frames={s:enrich(d) for s,d in collect(symbols,start,end,data,sample).items()}
    if min(map(len,frames.values()))<51 or len(aligned_returns(frames))<2: raise ValueError('Need 51 observations per symbol and overlapping dates')
    results.mkdir(parents=True,exist_ok=True)
    summarize(frames).to_csv(results/'statistics.csv'); aligned_returns(frames).corr().to_csv(results/'correlation.csv')
    for s,d in frames.items(): d.to_csv(results/f'{s}_metrics.csv')
    report=interpret(frames,symbols[0],source); (results/'analysis.md').write_text(report,encoding='utf-8')
    plot_all(frames,symbols[0],results,source); print(report)
    return frames

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--symbols',nargs='+',default=['AAPL','MSFT','GOOGL']); p.add_argument('--start',default='2021-01-01'); p.add_argument('--end',default='2025-01-01',help='exclusive'); p.add_argument('--sample',action='store_true',help='explicit synthetic data mode'); a=p.parse_args(); run(a.symbols,a.start,a.end,a.sample)
