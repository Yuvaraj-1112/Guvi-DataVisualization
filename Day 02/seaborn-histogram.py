import seaborn as sns
import matplotlib.pyplot as plt

sns.get_dataset_names()

df = sns.load_dataset("flights")
df.head()

sns.histplot(df["passengers"], kde=True)
plt.show()
