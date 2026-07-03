import pandas as pd

df = pd.read_csv("data/sslc_2026_district_wise_results.csv")
print(df.info())
print("\nMissing Values:")
print(df.isnull().sum())
df = df.fillna(0)
print("\nDuplicate Rows:", df.duplicated().sum())
df.drop_duplicates(inplace=True)
print(df.dtypes)
print(df.describe())
print(
    (df["Boys_Appeared"] + df["Girls_Appeared"] == df["Total_Appeared"]).all())
print(
    (df["Boys_Passed"] + df["Girls_Passed"] == df["Total_Passed"]).all())
print(
    (df["Boys_Failed"] + df["Girls_Failed"] == df["Total_Failed"]).all())
df["Boys_Pass_%"] = (
    df["Boys_Passed"] / df["Boys_Appeared"]
) * 100

df["Girls_Pass_%"] = (
    df["Girls_Passed"] / df["Girls_Appeared"]
) * 100

df["Total_Pass_%"] = (
    df["Total_Passed"] / df["Total_Appeared"]
) * 100


df["Boys_Fail_%"] = (
    df["Boys_Failed"] / df["Boys_Appeared"]
) * 100

df["Girls_Fail_%"] = (
    df["Girls_Failed"] / df["Girls_Appeared"]
) * 100



df["Gender_Gap"] = (
    df["Girls_Pass_%"] - df["Boys_Pass_%"]
)


df["District_Rank"] = (
    df["Total_Pass_%"]
    .rank(ascending=False)
    .astype(int)
)



def categorize(pass_percentage):

    if pass_percentage >= 97:
        return "Excellent"

    elif pass_percentage >= 94:
        return "Good"

    elif pass_percentage >= 90:
        return "Average"

    else:
        return "Needs Improvement"

df["Performance_Category"] = (
    df["Total_Pass_%"]
    .apply(categorize)
)

percentage_columns = [
    "Boys_Pass_%",
    "Girls_Pass_%",
    "Total_Pass_%",
    "Boys_Fail_%",
    "Girls_Fail_%",
    "Gender_Gap"
]

df[percentage_columns] = (
    df[percentage_columns]
    .round(2)
)



df.to_csv(
    "data/cleaned_sslc_2026.csv",
    index=False
)

print("Data preprocessing completed successfully!")
print(df.head())