import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys
import os

from sklearn.model_selection import GroupKFold
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

df = pd.read_csv("NCD_RisC_Nature_2026_BMI_child_adolescent_country_ageStd.csv")

caribbean = [
    "Antigua and Barbuda",
    "Bahamas",
    "Barbados",
    "Belize",
    "Cuba",
    "Dominica",
    "Dominican Republic",
    "Grenada",
    "Guyana",
    "Haiti",
    "Jamaica",
    "Saint Kitts and Nevis",
    "Saint Lucia",
    "Saint Vincent and the Grenadines",
    "Suriname",
    "Trinidad and Tobago"
]
caribbean_df = df[df["Country/Region/World"].isin(caribbean)]

#Clean up duplicates and find null values
print('Missing Values:')
print(caribbean_df.isnull().sum())
caribbean_df.drop_duplicates()

print('Shape:')
print(caribbean_df.shape)

#convert result to the csv file
caribbean_df.to_csv("caribbean_obesity_data.csv",index=False)

Obesity = "Prevalence of BMI > 2SD (obesity)"
Thinness = "Prevalence of BMI < -2SD (thinness)"
country = "Country/Region/World"



print(df['Year'].min())
print(df['Year'].max())



print(df.shape)


#Figures 
os.makedirs('charts', exist_ok=True)
caribbean_df["Obesity (%)"] = caribbean_df[Obesity] * 100
caribbean_df["Thinness (%)"] = caribbean_df[Thinness] * 100

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=caribbean_df,
    x="Year",
    y="Obesity (%)",
    hue="Sex",
    estimator="mean",
    errorbar=None
)

plt.title("Obesity Prevalence in the Caribbean (1980-2024)")
plt.xlabel("Year")
plt.ylabel("Obesity Prevalence (%)")
plt.legend(title="Sex")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("charts/obesity_trends.png", dpi =300, bbox_inches='tight')
plt.close()
