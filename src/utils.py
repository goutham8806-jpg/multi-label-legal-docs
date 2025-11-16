# src/utils.py
import pandas as pd

def load_dataset(file_path):
    """
    Load a CSV file into a pandas DataFrame.
    """
    return pd.read_csv(file_path)
