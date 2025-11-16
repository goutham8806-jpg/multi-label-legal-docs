# multi-label-legal-docs
Multi-Label Classification of Legal Documents - Data Analyst Project

# Multi-Label Classification of Legal Documents

## Project Overview
This project focuses on **multi-label classification of legal documents**. It is designed as a **Data Analyst project** to demonstrate skills in data preprocessing, exploratory data analysis (EDA), and basic text analytics on legal documents.

The dataset contains **legal documents** labeled with multiple categories such as `Contract`, `Criminal`, `Civil`, `Court Order`, `Agreement`, and `Legal Notice`.

---

## Folder Structure

Multi-Label Classification/
├── data/
│ ├── raw/ # Raw dataset (sample_1000.csv)
│ ├── processed/ # Processed dataset after cleaning and encoding
│ └── sample/ # Small sample dataset for testing
├── notebooks/
│ ├── 01_data_collection.ipynb
│ ├── 02_preprocessing.ipynb
│ ├── 03_EDA.ipynb
│ └── 04_dashboard.ipynb
├── src/
│ ├── preprocess.py # Data cleaning & multi-label encoding
│ ├── eda.py # Functions for exploratory data analysis
│ └── utils.py # Utility functions
├── README.md
└── LICENSE

markdown
Copy code

---

## Dataset
- **Rows:** 1000 documents  
- **Columns:**  
  - `Document_ID` : Unique identifier  
  - `Text` : Document content  
  - `Labels` : Multi-label categories separated by `;`  

**Note:** Processed data includes a cleaned text column and one-hot encoded labels for multi-label classification.

---

## Features / Steps

1. **Data Preprocessing**
   - Load raw CSV
   - Clean text (lowercase, remove extra spaces)
   - Split multi-labels
   - One-hot encode labels
   - Save processed dataset

2. **Exploratory Data Analysis (EDA)**
   - Visualize **label distribution**
   - Generate **co-occurrence heatmaps** for multi-labels
   - Word count distribution per document

3. **Notebooks**
   - `02_preprocessing.ipynb` → Data cleaning and preprocessing  
   - `03_EDA.ipynb` → EDA and visualizations  
   - `04_dashboard.ipynb` → Quick charts for insights  

---

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/goutham8806-jpg/multi-label-legal-docs.git
cd multi-label-legal-docs
Install required packages:

bash
Copy code
pip install pandas scikit-learn matplotlib seaborn notebook
Run the notebooks in Jupyter or PyCharm in order:

02_preprocessing.ipynb → Clean & encode data

03_EDA.ipynb → Explore dataset

04_dashboard.ipynb → Visualize quick insights

Skills Demonstrated
Python: pandas, scikit-learn, regex

Data Cleaning & Feature Engineering

Multi-Label Encoding

Exploratory Data Analysis (EDA)

Data Visualization (matplotlib, seaborn)

Project organization & GitHub workflow
