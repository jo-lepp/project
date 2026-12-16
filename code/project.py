import streamlit as st
import pandas as pd
import functions

st.title("Genome Pipeline Downstream Analysis")
st.subheader("A tool made for downstream analysis of genome data recovered from the AMEoBA-ME pipeline.")

file_choice = st.selectbox(
    "Choose your output file from the pipeline",
    ["incendi_bin_report.xlsx", "vanella_bin_report.xlsx", "Upload your own file"],
)

if file_choice == "Upload your own file":
    data_file = st.file_uploader(
        "Upload your output file from the pipeline (.xlsx format)",
        type=["xlsx"],
    )
else:
    data_file = file_choice

if data_file is not None:
    df = pd.read_excel(data_file)
    st.write("Data preview:")
    st.dataframe(df.head(), use_container_width=True)
else:
    df = None

filtering_criteria = st.multiselect(
    "Choose filtering criteria for bins",
    ["Quality Control", "Avg Gene Length", "Number of Contigs"],
)

eukaryote_complete_threshold = 60
eukaryote_contam_threshold = 5
bacteria_complete_threshold = 90
bacteria_contam_threshold = 5
gene_length_threshold = 500
num_contigs_threshold = 100

if "Quality Control" in filtering_criteria:
    st.write("Set completeness and contamination thresholds for eukaryotes and bacteria:")
    eukaryote_complete_threshold = st.slider(
        "Set minimum completeness threshold for eukaryotes", 0, 100, 60
    )
    eukaryote_contam_threshold = st.slider(
        "Set maximum contamination threshold for eukaryotes", 0, 100, 5
    )
    bacteria_complete_threshold = st.slider(
        "Set minimum completeness threshold for bacteria", 0, 100, 90
    )
    bacteria_contam_threshold = st.slider(
        "Set maximum contamination threshold for bacteria", 0, 100, 5
    )

if "Avg Gene Length" in filtering_criteria:
    gene_length_threshold = st.slider(
        "Set minimum average gene length threshold", 0, 2000, 500
    )

if "Number of Contigs" in filtering_criteria:
    num_contigs_threshold = st.slider(
        "Set maximum number of contigs threshold", 0, 1000, 100
    )

run_analysis = st.button("Run analysis", type="primary", disabled=df is None)

if run_analysis:
    filtered_euks = functions.extract_euks(df)
    filtered_bacteria = functions.extract_bacteria(df)

    if "Quality Control" in filtering_criteria:
        filtered_euks = functions.quality_control_euk(
            filtered_euks,
            eukaryote_complete_threshold,
            eukaryote_contam_threshold,
        )
        filtered_bacteria = functions.quality_control_bac(
            filtered_bacteria,
            bacteria_complete_threshold,
            bacteria_contam_threshold,
        )

    if "Avg Gene Length" in filtering_criteria:
        if filtered_euks.empty:
            st.warning("No eukaryotic genomes passed the filtering criteria.")
        else:
            filtered_euks = functions.filter_by_gene_length(
                filtered_euks, gene_length_threshold
            )
        if filtered_bacteria.empty:
            st.warning("No bacterial genomes passed the filtering criteria.")
        else:
            filtered_bacteria = functions.filter_by_gene_length(
                filtered_bacteria, gene_length_threshold
            )

    if "Number of Contigs" in filtering_criteria:
        if filtered_euks.empty:
            st.warning("No eukaryotic genomes passed the filtering criteria.")
        else:
            filtered_euks = functions.filter_by_num_contigs(
                filtered_euks, num_contigs_threshold
            )
        if filtered_bacteria.empty:
            st.warning("No bacterial genomes passed the filtering criteria.")
        else:
            filtered_bacteria = functions.filter_by_num_contigs(
                filtered_bacteria, num_contigs_threshold
            )

    st.success("Analysis complete")

    euk_summary = functions.summary_table(filtered_euks).assign(Genome_Type="Eukaryotic")
    bacteria_summary = functions.summary_table(filtered_bacteria).assign(
        Genome_Type="Bacterial"
    )

    euk_column, bacteria_column = st.columns(2)

    with euk_column:
        st.subheader("Filtered Eukaryotic Genomes")
        st.dataframe(filtered_euks, use_container_width=True)
        st.subheader("Eukaryotic Summary")
        st.dataframe(euk_summary.drop(columns="Genome_Type"), use_container_width=True)

    with bacteria_column:
        st.subheader("Filtered Bacterial Genomes")
        st.dataframe(filtered_bacteria, use_container_width=True)
        st.subheader("Bacterial Summary")
        st.dataframe(bacteria_summary.drop(columns="Genome_Type"), use_container_width=True)

    st.subheader("Visualizations")
    figure_column, bacterial_column = st.columns(2)
    with figure_column:
        st.pyplot(functions.plot_euks(filtered_euks, "Eukaryotic Completeness vs. Contamination"))
    with bacterial_column:
        st.pyplot(functions.plot_bacteria(filtered_bacteria, "Bacterial Completeness vs. Contamination"))

    summary_data = pd.concat([euk_summary, bacteria_summary], ignore_index=True)
    summary_csv = summary_data.to_csv(index=False).encode("utf-8-sig")
    st.subheader("Download Summary Statistics")
    st.download_button(
        label="Download summary CSV",
        data=summary_csv,
        file_name="summary_data.csv",
        mime="text/csv",
        on_click="ignore",
    )
