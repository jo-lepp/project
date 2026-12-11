"""Unit tests — each function on small inputs you can check by hand.

Write tests like these for the functions in your project.
"""
import pandas as pd
import functions

def test_extract_euks():
    df = pd.read_excel("/workspace/vanella_bin_report.xlsx")
    result = functions.extract_euks(df)
    wrong_count = 0
    for index, row in result.iterrows():
        if 'd_EUK' not in row['GVclass_classification']:
            wrong_count += 1
    assert wrong_count == 0, f"Found {wrong_count} non-eukaryotic genomes in the result."

def test_extract_bacteria():
    df = pd.read_excel("/workspace/vanella_bin_report.xlsx")
    result = functions.extract_bacteria(df)
    wrong_count = 0
    for index, row in result.iterrows():
        if 'd_Bacteria' not in row['GTDB_classification']:
            wrong_count += 1
    assert wrong_count == 0, f"Found {wrong_count} non-bacterial genomes in the result."

def test_quality_control_bac():
    complete_low = 80.0
    contam_high = 15.0
    df = pd.read_excel("/workspace/vanella_bin_report.xlsx")
    result = functions.quality_control_bac(df, complete_low, contam_high)
    wrong_count = 0
    for index, row in result.iterrows():
        if row['Completeness'] < complete_low or row['Contamination'] > contam_high:
            wrong_count += 1
    assert wrong_count == 0, f"Found {wrong_count} genomes that don't meet quality control criteria."

def test_quality_control_euk():
    complete_low = 20.0
    contam_high = 20.0
    df = pd.read_excel("/workspace/vanella_bin_report.xlsx")
    result = functions.quality_control_euk(df, complete_low, contam_high)
    wrong_count = 0
    for index, row in result.iterrows():
        if row['BUSCO_Complete_Single'] < complete_low or row['BUSCO_Complete_Duplicated'] > contam_high:
            wrong_count += 1
    assert wrong_count == 0, f"Found {wrong_count} eukaryotic genomes that don't meet quality control criteria."

def test_n50_range():
    df = pd.DataFrame({
        'Contig_N50': [1000, 2000, 3000, None, 4000]
    })
    min_n50, max_n50 = functions.n50_range(df)
    assert min_n50 == 1000, f"Expected min N50 to be 1000, got {min_n50}"
    assert max_n50 == 4000, f"Expected max N50 to be 4000, got {max_n50}"

def test_number_of_bins():
    df = pd.DataFrame({
        'Bin_ID': [1, 2, 3, 4, 5]
    })
    num_bins = functions.number_of_bins(df)
    assert num_bins == 5, f"Expected number of bins to be 5, got {num_bins}"

def test_summary_table():
    df = pd.DataFrame({
        'Contig_N50': [1000, 2000, 3000, None, 4000],
        'Average_Gene_Length': [500, 600, 700, 800, 900],
        'Genome_Size': [10000, 20000, 30000, 40000, 50000],
        'Max_Contig_Length': [1500, 2500, 3500, 4500, 5500]
    })
    summary = functions.summary_table(df)
    assert summary['Total Bins'][0] == 5, f"Expected total bins to be 5, got {summary['Total Bins'][0]}"
    assert summary['N50 Range'][0] == (1000.0, 4000.0), f"Expected N50 range to be (1000.0, 4000.0), got {summary['N50 Range'][0]}"
    assert summary['Avg_Gene_Length'][0] == 700.0, f"Expected average gene length to be 700.0, got {summary['Avg_Gene_Length'][0]}"
    assert summary['Avg_Genome_Size'][0] == 30000.0, f"Expected average genome size to be 30000.0, got {summary['Avg_Genome_Size'][0]}"
    assert summary['Max_Contig_Length'][0] == 5500.0, f"Expected max contig length to be 5500.0, got {summary['Max_Contig_Length'][0]}"

def test_total_analysis():
    df = pd.DataFrame({
            'Contig_N50': [1000, 2000, 3000, None, 4000],
            'Average_Gene_Length': [500, 600, 700, 800, 900],
            'Genome_Size': [10000, 20000, 30000, 40000, 50000],
            'Max_Contig_Length': [1500, 2500, 3500, 4500, 5500],
            'GVclass_classification': ['d_EUK', 'd_EUK', 'd_Bacteria', 'd_Bacteria', 'd_EUK'],
            'GTDB_classification': ['d_EUK', 'd_EUK', 'd_Bacteria', 'd_Bacteria', 'd_EUK'],
            'Completeness': [90, 85, 95, 80, 70],
            'Contamination': [5, 10, 3, 12, 20],
            'BUSCO_Complete_Single': [25, 30, 15, 10, 5],
            'BUSCO_Complete_Duplicated': [5, 10, 15, 20, 25]
        })
    euk_complete_low = 20.0
    euk_contam_high = 20.0
    bac_complete_low = 80.0
    bac_contam_high = 15.0
    euk_summary, bac_summary = functions.total_analysis(df, euk_complete_low, euk_contam_high, bac_complete_low, bac_contam_high)
    assert not euk_summary.empty, "Eukaryotic summary table is empty."
    assert not bac_summary.empty, "Bacterial summary table is empty."
    assert euk_summary['Total Bins'][0] == 3, f"Expected total eukaryotic bins to be 3, got {euk_summary['Total Bins'][0]}"
    assert bac_summary['Total Bins'][0] == 2, f"Expected total bacterial bins to be 2, got {bac_summary['Total Bins'][0]}"
    assert euk_summary['N50 Range'][0] == (1000.0, 4000.0), f"Expected eukaryotic N50 range to be (1000.0, 4000.0), got {euk_summary['N50 Range'][0]}"
    assert bac_summary['N50 Range'][0] == (3000.0, 4000.0), f"Expected bacterial N50 range to be (3000.0, 4000.0), got {bac_summary['N50 Range'][0]}"
    assert euk_summary['Avg_Gene_Length'][0] == 700.0, f"Expected average eukaryotic gene length to be 700.0, got {euk_summary['Avg_Gene_Length'][0]}"
    assert bac_summary['Avg_Gene_Length'][0] == 650.0, f"Expected average bacterial gene length to be 650.0, got {bac_summary['Avg_Gene_Length'][0]}"
    assert euk_summary['Avg_Genome_Size'][0] == 30000.0, f"Expected average eukaryotic genome size to be 30000.0, got {euk_summary['Avg_Genome_Size'][0]}"
    assert bac_summary['Avg_Genome_Size'][0] == 35000.0, f"Expected average bacterial genome size to be 35000.0, got {bac_summary['Avg_Genome_Size'][0]}"