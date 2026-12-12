import streamlit as st
import pandas as pd
import functions

# Streamlit app
    # choose input file from list
    # choose filtering criteria, input complete/contam thresholds
    # Output: separate dataframes for euks and bacteria, summary stats, plots of N50 and number of bins
    # other visualizations - allow user to choose x/y axis values?

st.title("Genome Pipeline Downstream Analysis")
st.subheader("A tool made for downstream analysis of genome data recovered from the AMoEBA-ME pipeline.")

# Choose input file
data_file = st.file_uploader("Upload your output file from the pipeline (.xlsx format)", type=["xlsx"])

#make data file into pd dataframe
if data_file is not None:
    df = pd.read_excel(data_file)
    st.write("Data preview:")
    st.dataframe(df.head(), use_container_width=True)

# choose filtering criteria, input complete/contam thresholds
filtering_criteria = st.multiselect("Choose filtering criteria for bins", ["Quality Control", "Avg Gene Length", "Number of Contigs"])

if "Quality Control" in filtering_criteria:
    st.write("Set completeness and contamination thresholds for eukaryotes and bacteria:")
    eukaryote_complete_threshold = st.slider("Set minimum completeness threshold for eukaryotes", 0, 100, 90)
    eukaryote_contam_threshold = st.slider("Set maximum contamination threshold for eukaryotes", 0, 100, 5)

    bacteria_complete_threshold = st.slider("Set minimum completeness threshold for bacteria", 0, 100, 90)
    bacteria_contam_threshold = st.slider("Set maximum contamination threshold for bacteria", 0, 100, 5)

if "Avg Gene Length" in filtering_criteria:
    gene_length_threshold = st.slider("Set minimum average gene length threshold", 0, 10000, 500)
if "Number of Contigs" in filtering_criteria:
    num_contigs_threshold = st.slider("Set maximum number of contigs threshold", 0, 1000, 100)

# Actual filtering of data based on user input

if data_file is not None:
    euks = functions.extract_euks(df)
    bacteria = functions.extract_bacteria(df)

    if "Quality Control" in filtering_criteria:
        filtered_euks = functions.quality_control_euk(df, eukaryote_complete_threshold, eukaryote_contam_threshold)
        filtered_bacteria = functions.quality_control_bac(df, bacteria_complete_threshold, bacteria_contam_threshold)

    if "Avg Gene Length" in filtering_criteria:
        filtered_euks = functions.filter_by_gene_length(filtered_euks, gene_length_threshold)
        filtered_bacteria = functions.filter_by_gene_length(filtered_bacteria, gene_length_threshold)

    if "Number of Contigs" in filtering_criteria:
        filtered_euks = functions.filter_by_num_contigs(filtered_euks, num_contigs_threshold)
        filtered_bacteria = functions.filter_by_num_contigs(filtered_bacteria, num_contigs_threshold)

    st.write("Filtered Eukaryotic Genomes:")
    st.dataframe(filtered_euks)

    st.write("Filtered Bacterial Genomes:")
    st.dataframe(filtered_bacteria)

# Visualizations

st.write("Visualizations of filtered data:")
functions.plot_euks(filtered_euks)
functions.plot_bacteria(filtered_bacteria)