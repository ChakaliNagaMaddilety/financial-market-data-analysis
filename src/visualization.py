"""Eight reproducible publication-quality charts."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from .financial_metrics import aligned_returns

def plot_all(frames,primary,directory,source):
    directory.mkdir(parents=True,exist_ok=True)
    sns.set_theme(style='whitegrid',palette='deep')
    d = frames[primary]
    def save(name,title,ylabel,draw):
        fig,ax = plt.subplots(figsize=(10,5))
        draw(ax)
        ax.set(title=f'{title} | {source}',ylabel=ylabel,xlabel='Date' if name not in ('05_distribution','08_correlation') else ('Daily return (%)' if name=='05_distribution' else 'Stock'))
        fig.tight_layout(); fig.savefig(directory/f'{name}.png',dpi=220); plt.close(fig)
    save('01_price',f'{primary} adjusted close','Price (USD)',lambda a:d['Adj Close'].plot(ax=a))
    save('02_moving_averages',f'{primary} moving averages','Price (USD)',lambda a:d[['Adj Close','MA20','MA50']].plot(ax=a))
    save('03_returns',f'{primary} daily returns','Return (%)',lambda a:(100*d.Return).plot(ax=a,linewidth=.65))
    save('04_volume',f'{primary} volume','Shares',lambda a:d[['Volume','VolumeMA20']].plot(ax=a,alpha=.8))
    save('05_distribution',f'{primary} return distribution','Count',lambda a:a.hist(100*d.Return.dropna(),bins=40,edgecolor="white"))
    save('06_volatility',f'{primary} 20-session annualized volatility','Volatility (%)',lambda a:(100*d.Volatility).plot(ax=a))
    prices=pd.concat({s:f['Adj Close'] for s,f in frames.items()},axis=1,join='inner').dropna()
    save('07_comparison','Common-date performance','Growth of 100',lambda a:(100*prices/prices.iloc[0]).plot(ax=a))
    save('08_correlation','Pearson return correlation','Stock',lambda a:sns.heatmap(aligned_returns(frames).corr(),annot=True,vmin=-1,vmax=1,cmap='vlag',ax=a))
