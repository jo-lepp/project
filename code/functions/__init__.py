# Setup for final project

from .cleaning import extract_euks, extract_bacteria, quality_control_bac, quality_control_euk
from .analysis import n50_range, number_of_bins, summary_table, total_analysis
__all__ = ['extract_euks', 'extract_bacteria', 'quality_control_bac', 'quality_control_euk', 'n50_range', 'number_of_bins', 'summary_table', 'total_analysis']