# analysis: contig N50 range, number of bins, control for nothing in the df/make table

import pandas as pd
from cleaning import extract_euks, extract_bacteria, quality_control_bac, quality_control_euk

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
        'Avg_Gene_Length': [df['Average_Gene_Length'].mean()],
        'Avg_Genome_Size': [df['Genome_Size'].mean()],
        'Max_Contig_Length': [df['Max_Contig_Length'].max()]
        # look at other stats?
    }
    return pd.DataFrame(summary)

def total_analysis(df, euk_complete_low, euk_contam_high, bac_complete_low, bac_contam_high):
    """
    Perform total analysis on the dataframe and return a summary table.
    
    Parameters:
    df (pd.DataFrame): Input dataframe containing genome data.
    
    Returns:
    tuple: Summary tables for eukaryotic and bacterial genomes.
    """
    df_copy = df.copy()
    euk_df = extract_euks(df_copy)
    bac_df = extract_bacteria(df_copy)
    if euk_df.empty:
        print("No eukaryotic genomes found in the dataframe.")
    if bac_df.empty:
        print("No bacterial genomes found in the dataframe.")
    euk_filtered = quality_control_euk(euk_df, euk_complete_low, euk_contam_high)
    bac_filtered = quality_control_bac(bac_df, bac_complete_low, bac_contam_high)
    if euk_filtered.empty:
        print("No eukaryotic genomes passed the quality control criteria.")
    if bac_filtered.empty:
        print("No bacterial genomes passed the quality control criteria.")
    euk_summary = summary_table(euk_filtered)
    bac_summary = summary_table(bac_filtered)
    return euk_summary, bac_summary

