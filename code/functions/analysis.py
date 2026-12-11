# analysis: contig N50 range, number of bins, control for nothing in the df/make table

import pandas as pd

def n50_range(df):
    """
    Calculate the range of N50 values for contigs in the dataframe.
    
    Parameters:
    df (pd.DataFrame): Input dataframe containing genome data.
    
    Returns:
    tuple: Minimum and maximum N50 values.
    """
    n50_values = df['Contig_N50'].dropna()
    return n50_values.min(), n50_values.max()

def number_of_bins(df):
    """
    Count the number of bins in the dataframe.
    
    Parameters:
    df (pd.DataFrame): Input dataframe containing genome data.
    
    Returns:
    int: Number of bins.
    """
    return len(df)

def summary_table(df):
    """
    Create a summary table with key statistics from the dataframe.
    
    Parameters:
    df (pd.DataFrame): Input dataframe containing genome data.
    
    Returns:
    pd.DataFrame: Summary table with statistics.
    """
    summary = {
        'Total Bins': [number_of_bins(df)],
        'N50 Range': [n50_range(df)],
        # look at other stats
    }
    return pd.DataFrame(summary)