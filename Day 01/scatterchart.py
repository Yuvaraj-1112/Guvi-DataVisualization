import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("sales_data.csv")

plt.figure(figsize =(10,6))
plt.bar(data["Product"], data["Units Sold"], color ='lavender')
plt.title("Units Sold by Product")
plt.xlabel("Product")
plt.ylabel("Units Sold")

plt.figure(figsize=(6,4))
plt.scatter(data["Revenue"], data["Profit"], color='cyan', s=100)
plt.title("Revenue V Profit")
plt.xlabel("Revenue")
plt.ylabel("Profit")

plt.show()
