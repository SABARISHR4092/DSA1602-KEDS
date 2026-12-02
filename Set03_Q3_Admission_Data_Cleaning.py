"""Set 3 - Q3: Admission data profiling and cleaning."""
import pandas as pd
data = {
    "student_id": [101,102,103,103,104,105],
    "name": [" Ravi ", "ANU", "Kavin", "Kavin", "Latha", "Mohan"],
    "state": [" tamil nadu", "KERALA", " Tamil Nadu ", "Tamil Nadu", None, "kerala"],
    "age": [19,20,210,210,18,22],
    "marks": [88,None,76,76,91,83],
    "family_income": [350000,420000,9800000,9800000,None,510000]
}
df = pd.DataFrame(data)
print("Original shape:", df.shape)
print("\nMissing values:\n", df.isna().sum())
print("\nDuplicate rows:", df.duplicated().sum())
df["name"] = df["name"].str.strip().str.title()
df["state"] = df["state"].str.strip().str.title()
df = df.drop_duplicates(subset="student_id", keep="first")
df.loc[~df["age"].between(15,60), "age"] = pd.NA
# Extreme income flagged using IQR rather than silently deleting it.
q1, q3 = df["family_income"].quantile([.25,.75]); iqr = q3-q1
df["income_outlier"] = (df["family_income"] < q1-1.5*iqr) | (df["family_income"] > q3+1.5*iqr)
print("\nCleaned data:\n", df.to_string(index=False))
print("\nIncome outlier flags:\n", df[["student_id","family_income","income_outlier"]].to_string(index=False))
