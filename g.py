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

#calculation for outliers and quantiles for obesity and thinness 


print(df['Year'].min())
print(df['Year'].max())



print(df.shape)

#outlier calculations
def calculate_outliers(data, column, name):
    values = data[column].dropna()
    Q1 = values.quantile(0.25)
    Q3 = values.quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - (1.5 * IQR)
    upper_bound = Q3 + (1.5 * IQR)

    outliers = data[
        (data[column] < lower_bound) |
        (data[column] > upper_bound)
    ].copy()

    print(
        outliers[
            [
                "Country/Region/World",
                "Year",
                "Sex",
                column
            ]
        ].to_string(index=False)
    )

    # Save outliers to CSV
    outliers.to_csv(
        "charts/" + name.lower() + "_outliers.csv",
        index=False
    )

    return outliers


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

# Chart 2

plt.figure(figsize=(8, 6))

sns.boxplot(
    data=caribbean_df,
    x="Sex",
    y="Obesity (%)"
)

plt.title("Obesity Prevalence Distribution by Sex")
plt.xlabel("Sex")
plt.ylabel("Obesity Prevalence (%)")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("charts/obesity_by_sex.png", dpi =300, bbox_inches='tight')
plt.close()

 # Chart 3
Obesity_Country = (
    caribbean_df.groupby(country)["Obesity (%)"]
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)

plt.figure(figsize=(12, 8))

sns.barplot(
    data=Obesity_Country,
    x="Obesity (%)",
    y=country
)

plt.title("Average Obesity Prevalence by Caribbean Country")
plt.xlabel("Average Obesity Prevalence (%)")
plt.ylabel("Country")
plt.savefig("charts/obesity_by_country.png", dpi =300, bbox_inches='tight')
plt.close()

 # chart 4

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=caribbean_df,
    x="Year",
    y="Thinness (%)",
    hue="Sex",
    estimator="mean",
    errorbar=None
)

plt.title("Thinness Prevalence in the Caribbean (1980-2024)")
plt.xlabel("Year")
plt.ylabel("Thinness Prevalence (%)")
plt.legend(title="Sex")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("charts/thinness_trends.png", dpi =300, bbox_inches='tight')
plt.close()

 # Chart 5

plt.figure(figsize=(8, 6))

sns.boxplot(
    data=caribbean_df,
    x="Sex",
    y="Thinness (%)"
)

plt.title("Thinness Prevalence Distribution by Sex")
plt.xlabel("Sex")
plt.ylabel("Thinness Prevalence (%)")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("charts/thinness_by_sex.png", dpi =300, bbox_inches='tight')
plt.close()

 # Chart 6

thinness_country = (
    caribbean_df.groupby(country)["Thinness (%)"]
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)

plt.figure(figsize=(12, 8))

sns.barplot(
    data=thinness_country,
    x="Thinness (%)",
    y=country
)

plt.title("Average Thinness Prevalence by Caribbean Country")
plt.xlabel("Average Thinness Prevalence (%)")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("charts/thinness_by_country.png", dpi =300, bbox_inches='tight')
plt.close()

