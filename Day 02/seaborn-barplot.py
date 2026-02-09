import seaborn as sns
import matplotlib.pyplot as plt

sns.get_dataset_names()

df = sns.load_dataset("flights")
df.head()

sns.barplot(x="year", y="passengers", data=df, color = "red")
plt.title("Passenger count")
plt.show()
