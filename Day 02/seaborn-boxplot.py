import seaborn as sns
import matplotlib.pyplot as plt

sns.get_dataset_names()

df = sns.load_dataset("flights")
df.head()

sns.boxplot(y=[-13,0,1,4,8,24])
plt.show()
