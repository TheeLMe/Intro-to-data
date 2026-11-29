import pandas as pd
import matplotlib.pyplot as plt, seaborn 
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
print(caribbean_df.isnull().sum())
caribbean_df.drop_duplicates()

print(caribbean_df.shape)

#convert result to the csv file
caribbean_df.to_csv(
    "caribbean_obesity_data.csv",
    index=False
)

print(df['Year'].min())
print(df['Year'].max())

print(df.shape)
