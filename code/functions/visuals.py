# To make visualizations of genome data

import seaborn as sns
import matplotlib.pyplot as plt


def plot_euks(df, title):
    if df.empty:
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.set_title(title)
        ax.set_xlabel("Completeness")
        ax.set_ylabel("Contamination")
        return fig
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(
        data=df,
        x="BUSCO_Complete_Single",
        y="BUSCO_Complete_Duplicated",
        ax=ax,
    )
    ax.set_title(title)
    ax.set_xlabel("Completeness")
    ax.set_ylabel("Contamination")
    return fig


def plot_bacteria(df, title):
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(
        data=df,
        x="Completeness",
        y="Contamination",
        ax=ax,
    )
    ax.set_title(title)
    ax.set_xlabel("Completeness")
    ax.set_ylabel("Contamination")
    return fig

