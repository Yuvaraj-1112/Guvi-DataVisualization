import seaborn as sns
import matplotlib.pyplot as plt

sns.get_dataset_names()

df = sns.load_dataset("flights")
df.head()

sns.lineplot(x="year", y="passengers", data=df,color = "purple")
plt.title("Passenger Growth Over Years")
plt.show()
