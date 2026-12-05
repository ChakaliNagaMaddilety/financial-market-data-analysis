import numpy as np
import pandas as pd
from src.financial_metrics import daily_returns,moving_average,rolling_volatility,enrich,aligned_returns

def test_returns():
    r=daily_returns(pd.Series([100,110,99])); assert np.isnan(r.iloc[0]); np.testing.assert_allclose(r.iloc[1:],[.1,-.1])
def test_ma():
    np.testing.assert_allclose(moving_average(pd.Series([1,2,3,4]),3).iloc[2:],[2,3]); assert moving_average(pd.Series([1,2]),3).isna().all()
def test_volatility():
    r=pd.Series([.01,.02,.03]); assert np.isclose(rolling_volatility(r,3).iloc[-1],.01*np.sqrt(252))
def test_cumulative():
    d=enrich(pd.DataFrame({'Adj Close':[100,110,99],'Volume':[1,2,3]})); assert np.isclose(d.Cumulative.iloc[-1],-.01)
def test_alignment():
    a=pd.DataFrame({'Adj Close':[100,110,120]},index=[1,2,3]); b=pd.DataFrame({'Adj Close':[50,60]},index=[1,3]); assert np.isclose(aligned_returns({'a':a,'b':b}).iloc[0,0],.2)
