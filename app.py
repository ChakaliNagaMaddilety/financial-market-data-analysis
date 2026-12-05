"""Optional Streamlit dashboard; pip install streamlit."""
import streamlit as st
from src.data_collection import download,sample_data
from src.data_cleaning import clean_data
from src.financial_metrics import enrich,summarize
st.title('Financial Market Data Analysis')
symbols=st.multiselect('Symbols',['AAPL','MSFT','GOOGL'],default=['AAPL','MSFT','GOOGL'])
start=st.date_input('Start',value=__import__('datetime').date(2021,1,1)); end=st.date_input('End (exclusive)',value=__import__('datetime').date(2025,1,1))
sample=st.checkbox('Use synthetic sample data',value=True)
if sample: st.warning('Synthetic demonstration, not historical stock data')
if st.button('Analyze'):
    try:
        if not symbols or start>=end: raise ValueError('Choose symbols and a valid date range')
        frames={s:enrich(clean_data((sample_data if sample else download)(s,str(start),str(end)))) for s in symbols}
        st.dataframe(summarize(frames))
        for s,d in frames.items():
            st.subheader(s); st.line_chart(d[['Adj Close','MA20','MA50']]); st.line_chart(d[['Return','Volatility']]*100)
    except Exception as exc: st.error(str(exc))
