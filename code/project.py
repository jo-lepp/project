import streamlit as st
import pandas as pd
import functions

# Streamlit app
    # choose input file from list
    # choose filtering criteria, input complete/contam thresholds
    # Output: separate dataframes for euks and bacteria, summary stats, plots of N50 and number of bins
    # other visualizations - allow user to choose x/y axis values?

# Choose input file

data_file = st.file_uploader("Upload your genome data file (.xlsx format)", type=["xlsx"])

# choose filtering criteria, input complete/contam thresholds

st.multiselect()