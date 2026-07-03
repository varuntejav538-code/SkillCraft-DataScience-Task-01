import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("API_SP.POP.TOTL.MA.IN_DS2_en_csv_v2_6594.csv", skiprows=4)

# Select Country Name and 2025 Population columns
population = df[["Country Name", "2025"]]

# Remove missing values
population = population.dropna()

# Get Top 10 countries by population
top10 = population.sort_values(by="2025", ascending=False).head(10)

# Create Bar Chart
plt.figure(figsize=(12,6))
plt.bar(top10["Country Name"], top10["2025"])

plt.title("Top 10 Most Populated Countries (2025)")
plt.xlabel("Country")
plt.ylabel("Population")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("bargraph.png")

plt.show()