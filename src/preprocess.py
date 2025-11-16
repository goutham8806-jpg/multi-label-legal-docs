# src/preprocess.py
import pandas as pd
import re
from sklearn.preprocessing import MultiLabelBinarizer
import os


def load_and_clean(file_path, save_processed=True):
    """
    Load a raw CSV of legal documents, clean text, encode multi-labels,
    and optionally save the processed dataset to data/processed/.

    Parameters:
        file_path (str): Path to the raw CSV file.
        save_processed (bool): Whether to save the processed CSV.

    Returns:
        df (DataFrame): Cleaned and encoded dataframe.
    """
    # Load dataset
    df = pd.read_csv(file_path)

    # Clean text
    df['Cleaned_Text'] = df['Text'].apply(lambda x: re.sub(r'\s+', ' ', x.lower()))

    # Split labels
    df['Label_List'] = df['Labels'].str.split(';')

    # Multi-label encoding
    mlb = MultiLabelBinarizer()
    df_labels = pd.DataFrame(mlb.fit_transform(df['Label_List']), columns=mlb.classes_)
    df = pd.concat([df, df_labels], axis=1)

    # Save processed dataset
    if save_processed:
        processed_dir = os.path.join(os.path.dirname(file_path), "..", "processed")
        os.makedirs(processed_dir, exist_ok=True)
        processed_file_path = os.path.join(processed_dir, os.path.basename(file_path).replace(".csv", "_processed.csv"))
        df.to_csv(processed_file_path, index=False)
        print(f"Processed dataset saved to: {processed_file_path}")

    return df
