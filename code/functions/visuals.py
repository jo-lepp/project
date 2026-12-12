# To make visualizations of genome data

# scatterplot of complete/contam

import seaborn as sns
import matplotlib.pyplot as plt

def plot_euks(df, title):
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='BUSCO_Complete_Single', y='BUSCO_Complete_Duplicated')
    plt.title(title)
    plt.xlabel('Completeness')
    plt.ylabel('Contamination')
    plt.show()

def plot_bacteria(df, title):
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='Completeness', y='Contamination')
    plt.title(title)
    plt.xlabel('Completeness')
    plt.ylabel('Contamination')
    plt.show()

