#cleaning: extracting euks, extracting bacteria, extracting based on completeness/contam criteria
# Four functions: extract_euks, extract_bacteria, quality_control_bac, quality_control_euk

import pandas as pd

def extract_euks(df): 
    """
    Extract eukaryotic genomes from the dataframe.
    
    Parameters:
    df (pd.DataFrame): Input dataframe containing genome data.
    
    Returns:
    pd.DataFrame: Dataframe containing only eukaryotic genomes.
    """
    all_df = df.copy()
    euks_df = pd.DataFrame()
    for index, row in all_df.iterrows():
        if 'd_EUK' in row['GVclass_classification']:
            euks_df = pd.concat([euks_df, row.to_frame().T], ignore_index=True)
    return euks_df

def extract_bacteria(df):
    """
    Extract bacterial genomes from the dataframe.
    
    Parameters:
    df (pd.DataFrame): Input dataframe containing genome data.
    
    Returns:
    pd.DataFrame: Dataframe containing only bacterial genomes.
    """
    all_df = df.copy()
    bacteria_df = pd.DataFrame()
    for index, row in all_df.iterrows():
        if 'Bacteria' in row['GTDB_classification']:
            bacteria_df = pd.concat([bacteria_df, row.to_frame().T], ignore_index=True)
    return bacteria_df

def quality_control_bac(df, complete_low, contam_high):
    """
    Filter genomes based on completeness and contamination criteria.
    
    Parameters:
    df (pd.DataFrame): Input dataframe containing genome data.
    complete_low (float): Minimum completeness threshold.
    contam_high (float): Maximum contamination threshold.
    
    Returns:
    pd.DataFrame: Dataframe containing genomes that meet the quality criteria.
    """
    all_df = df.copy()
    filtered_df = pd.DataFrame()
    for index, row in all_df.iterrows():
        if row['Completeness'] >= complete_low and row['Contamination'] <= contam_high:
            filtered_df = pd.concat([filtered_df, row.to_frame().T], ignore_index=True)
    return filtered_df

def quality_control_euk(df, complete_low, contam_high):
    """
    Filter eukaryotic genomes based on completeness and contamination criteria.
    
    Parameters:
    df (pd.DataFrame): Input dataframe containing genome data.
    complete_low (float): Minimum completeness threshold.
    contam_high (float): Maximum contamination threshold.
    
    Returns:
    pd.DataFrame: Dataframe containing eukaryotic genomes that meet the quality criteria.
    """
    all_df = df.copy()
    filtered_df = pd.DataFrame()
    for index, row in all_df.iterrows():
        if row['BUSCO_Complete_Single'] >= complete_low and row['BUSCO_Complete_Duplicated'] <= contam_high:
            filtered_df = pd.concat([filtered_df, row.to_frame().T], ignore_index=True)
    return filtered_df

# gene length

def filter_by_gene_length(df, min_length):
    """
    Filter genomes based on average gene length.
    
    Parameters:
    df (pd.DataFrame): Input dataframe containing genome data.
    min_length (float): Minimum average gene length threshold.
    
    Returns:
    pd.DataFrame: Dataframe containing genomes that meet the gene length criteria.
    """
    all_df = df.copy()
    filtered_df = pd.DataFrame()
    for index, row in all_df.iterrows():
        if row['Average_Gene_Length'] >= min_length:
            filtered_df = pd.concat([filtered_df, row.to_frame().T], ignore_index=True)
    return filtered_df

#num contigs

def filter_by_num_contigs(df, max_contigs):
    """
    Filter genomes based on the number of contigs.
    
    Parameters:
    df (pd.DataFrame): Input dataframe containing genome data.
    max_contigs (int): Maximum number of contigs threshold.
    
    Returns:
    pd.DataFrame: Dataframe containing genomes that meet the contig count criteria.
    """
    all_df = df.copy()
    filtered_df = pd.DataFrame()
    for index, row in all_df.iterrows():
        if row['Total_Contigs'] <= max_contigs:
            filtered_df = pd.concat([filtered_df, row.to_frame().T], ignore_index=True)
    return filtered_df