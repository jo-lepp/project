# Setup for final project

from .cleaning import (
    extract_euks,
    extract_bacteria,
    quality_control_bac,
    quality_control_euk,
    filter_by_gene_length,
    filter_by_num_contigs,
)
from .analysis import n50_range, number_of_bins, summary_table, total_analysis
from .visuals import plot_euks, plot_bacteria

__all__ = [
    "extract_euks",
    "extract_bacteria",
    "quality_control_bac",
    "quality_control_euk",
    "filter_by_gene_length",
    "filter_by_num_contigs",
    "n50_range",
    "number_of_bins",
    "summary_table",
    "total_analysis",
    "plot_euks",
    "plot_bacteria",
]