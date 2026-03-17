import pandas as pd
import matplotlib.pyplot as plt

data=pd.read_csv("unemployment_dataset.csv")
print(data.head())
year_data=data.groupby("Year")[["Job_Openings_Millions","Hires_Millions","Layoffs_Millions"]].mean()

year_data.plot()
plt.title("Unemployment Analysis")
plt.xlabel("Year")
plt.ylabel("Values")
plt.show()

