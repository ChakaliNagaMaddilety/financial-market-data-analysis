import pandas as pd
import pytest
from src.data_cleaning import clean_data,COLUMNS

def frame():
    return pd.DataFrame([[10,12,9,11,11,100]]*4,columns=COLUMNS,index=['2024-01-03','2024-01-01','2024-01-01','bad'])
def test_dates_duplicates():
    d=clean_data(frame()); assert len(d)==2 and d.index.is_monotonic_increasing

def test_missing():
    d=frame(); d.iloc[0,0]=None; assert len(clean_data(d))==1

def test_invalid():
    d=frame(); d['Volume']=-1
    with pytest.raises(ValueError): clean_data(d)
