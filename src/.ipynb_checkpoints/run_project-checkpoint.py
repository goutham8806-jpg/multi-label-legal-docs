# noinspection PyUnresolvedReferences
from src.preprocess import load_and_clean
# noinspection PyUnresolvedReferences
from src.eda import plot_label_distribution, plot_cooccurrence

# Load and clean raw dataset
df = load_and_clean(r"C:\Users\Goutham\Multi-Label Classification of Legal Documents\data\raw\sample_1000.csv")

# Perform EDA
plot_label_distribution(df)

labels = ["Contract", "Criminal", "Civil", "Court Order", "Agreement", "Legal Notice"]
plot_cooccurrence(df, labels)
