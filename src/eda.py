# src/eda.py
import matplotlib.pyplot as plt
# noinspection PyUnresolvedReferences
import seaborn as sns
from itertools import combinations
import pandas as pd

def plot_label_distribution(df):
    """
    Plot the distribution of all labels in the dataset.
    """
    all_labels = df['Labels'].str.split(";").explode()
    plt.figure(figsize=(10,6))
    sns.countplot(y=all_labels, order=all_labels.value_counts().index)
    plt.title("Label Distribution")
    plt.show()

def plot_cooccurrence(df, labels_list):
    """
    Plot the co-occurrence matrix of labels.
    """
    co_matrix = pd.DataFrame(0, index=labels_list, columns=labels_list)
    for lbls in df['Labels']:
        lbls_split = lbls.split(";")
        for a, b in combinations(lbls_split, 2):
            co_matrix.loc[a, b] += 1
            co_matrix.loc[b, a] += 1
    plt.figure(figsize=(8,6))
    sns.heatmap(co_matrix, annot=True, cmap='Blues')
    plt.title("Label Co-occurrence Heatmap")
    plt.show()
