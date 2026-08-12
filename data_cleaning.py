<<<<<<< HEAD
import pandas as pd

# Load dataset
df = pd.read_csv("House_Prediction.csv")

print("Original Dataset Shape:", df.shape)

# Remove duplicate rows
df = df.drop_duplicates()

# Remove rows where price is missing
df = df.dropna(subset=["price"])

# Fill numerical missing values
numeric_columns = df.select_dtypes(
    include=["int64", "float64"]
).columns

for column in numeric_columns:
    df[column] = df[column].fillna(
        df[column].median()
    )

# Fill categorical missing values
categorical_columns = df.select_dtypes(
    include=["object"]
).columns

for column in categorical_columns:
    df[column] = df[column].fillna(
        df[column].mode()[0]
    )

# Save cleaned dataset
df.to_csv(
    "cleaned_house_data.csv",
    index=False
)

print("Data Cleaning Completed!")
=======
import pandas as pd

# Load dataset
df = pd.read_csv("House_Prediction.csv")

print("Original Dataset Shape:", df.shape)

# Remove duplicate rows
df = df.drop_duplicates()

# Remove rows where price is missing
df = df.dropna(subset=["price"])

# Fill numerical missing values
numeric_columns = df.select_dtypes(
    include=["int64", "float64"]
).columns

for column in numeric_columns:
    df[column] = df[column].fillna(
        df[column].median()
    )

# Fill categorical missing values
categorical_columns = df.select_dtypes(
    include=["object"]
).columns

for column in categorical_columns:
    df[column] = df[column].fillna(
        df[column].mode()[0]
    )

# Save cleaned dataset
df.to_csv(
    "cleaned_house_data.csv",
    index=False
)

print("Data Cleaning Completed!")
>>>>>>> 8ae6221e7dc658838cad22330d642a0de2bdff87
print("Final Shape:", df.shape)