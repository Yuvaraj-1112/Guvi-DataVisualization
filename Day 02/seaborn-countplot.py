import seaborn as sns
import matplotlib.pyplot as plt

sns.get_dataset_names()

df = sns.load_dataset("flights")
df.head()

sns.countplot(x='month', data=df)
plt.xticks()
plt.title('Number of Records per month')
plt.show()
