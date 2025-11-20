import streamlit as st
import pandas as pd
import numpy as np

col1, col2 = st.columns(2)

data = pd.DataFrame(
    np.random.rand(20,3),
    columns=['dubai', 'sharjah', 'abu dhabi']
)

with col1:
    st.line_chart(data)
with col2:
    st.bar_chart(data)
    