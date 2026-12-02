
import pandas as pd

# Load the CSV dataset
df = pd.read_csv("students.csv")

# Display the original dataset
print("ORIGINAL DATASET")
print(df)

# Display basic information
print("\nDATASET INFORMATION")
print(df.info())

# Display missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Handle missing values

# Fill missing Age with median age
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Age"] = df["Age"].fillna(df["Age"].median())

# Fill missing Marks with median marks
df["Marks"] = df["Marks"].fillna(df["Marks"].median())

# Display missing values after cleaning
print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

# Display updated dataset
print("\nDATASET AFTER HANDLING MISSING VALUES")
print(df)

# Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Display dataset after removing duplicates
print("\nDATASET AFTER REMOVING DUPLICATES")
print(df)

# Check duplicates after cleaning
print("\nDUPLICATES AFTER CLEANING")
print(df.duplicated().sum())
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

# Handle invalid marks

# Replace marks outside 0-100 with missing values
df.loc[(df["Marks"] < 0) | (df["Marks"] > 100), "Marks"] = pd.NA

# Fill invalid marks with median
df["Marks"] = df["Marks"].fillna(df["Marks"].median())

# Display updated marks
print("\nMARKS AFTER CLEANING")
print(df[["Name", "Marks"]])

# Check data types after cleaning
print("\nDATA TYPES AFTER CLEANING")
print(df.dtypes)

# Statistical analysis

print("\nBASIC STATISTICS")
print(df.describe())

# Calculate mean
print("\nAVERAGE MARKS")
print(df["Marks"].mean())

# Calculate median
print("\nMEDIAN MARKS")
print(df["Marks"].median())

# Count students by department
print("\nDEPARTMENT-WISE STUDENT COUNT")
print(df["Department"].value_counts())

# Count students by gender
print("\nGENDER-WISE STUDENT COUNT")
print(df["Gender"].value_counts())

# Save the cleaned dataset

df.to_csv("cleaned_students.csv", index=False)

print("\nCleaned dataset saved successfully!")
