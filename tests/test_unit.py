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