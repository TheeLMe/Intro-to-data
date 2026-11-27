import pandas as pd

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

print(caribbean_df.shape)

caribbean_df.to_csv(
    "caribbean_obesity_data.csv",
    index=False
)

print(df['Year'].min())
print(df['Year'].max())

print(df.shape)