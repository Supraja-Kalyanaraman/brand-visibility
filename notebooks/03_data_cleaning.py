# ============================================
# STEP 3: DATA CLEANING
# ============================================

import pandas as pd
import numpy as np

# ============================================
# PART 1: LOAD MERGED DATA
# ============================================

print("=" * 50)
print("LOADING MERGED DATASET")
print("=" * 50)

df = pd.read_csv("../data/merged_data.csv")
print(f"✅ Loaded: {df.shape[0]} rows, {df.shape[1]} columns")

# ============================================
# PART 2: BASIC INFO
# ============================================

print("\n" + "=" * 50)
print("BASIC DATASET INFO")
print("=" * 50)
print(f"Total Rows: {df.shape[0]}")
print(f"Total Columns: {df.shape[1]}")
print("\nColumn Data Types:")
print(df.dtypes)

# ============================================
# PART 3: MISSING VALUES
# ============================================

print("\n" + "=" * 50)
print("MISSING VALUES")
print("=" * 50)

missing = df.isnull().sum()
missing_pct = (df.isnull().sum() / len(df)) * 100

missing_df = pd.DataFrame({
    "Missing Count": missing,
    "Missing %": missing_pct.round(2)
})
print(missing_df)

# ============================================
# PART 4: FIX PRICE COLUMNS
# ============================================

print("\n" + "=" * 50)
print("FIXING PRICE COLUMNS")
print("=" * 50)

# Remove $ signs, commas, text like "/mo"
for col in ["price", "raw_price"]:
    if col in df.columns:
        df[col] = df[col].astype(str)
        df[col] = df[col].str.replace("$", "", regex=False)
        df[col] = df[col].str.replace(",", "", regex=False)
        df[col] = df[col].str.replace("/mo", "", regex=False)
        df[col] = df[col].str.replace("/month", "", regex=False)
        df[col] = df[col].str.extract(r"(\d+\.?\d*)")  # keep only numbers
        df[col] = pd.to_numeric(df[col], errors="coerce")

print("✅ Price columns cleaned and converted to numeric")

# ============================================
# PART 5: FIX REVIEWS COLUMN
# ============================================

print("\n" + "=" * 50)
print("FIXING REVIEWS COLUMN")
print("=" * 50)

if "reviews" in df.columns:
    df["reviews"] = df["reviews"].astype(str)
    df["reviews"] = df["reviews"].str.replace(",", "", regex=False)
    df["reviews"] = df["reviews"].str.replace("many", "0", regex=False)
    df["reviews"] = df["reviews"].str.replace("Not Available", "0", regex=False)
    df["reviews"] = pd.to_numeric(df["reviews"], errors="coerce")
    df["reviews"] = df["reviews"].fillna(0).astype(int)

print("✅ Reviews column cleaned")

# ============================================
# PART 6: FIX RATING COLUMN
# ============================================

print("\n" + "=" * 50)
print("FIXING RATING COLUMN")
print("=" * 50)

if "rating" in df.columns:
    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
    # Rating must be between 0 and 5
    df.loc[df["rating"] > 5, "rating"] = np.nan
    df.loc[df["rating"] < 0, "rating"] = np.nan
    df["rating"] = df["rating"].fillna(df["rating"].median())

print("✅ Rating column cleaned")

# ============================================
# PART 7: FIX POSITION COLUMN
# ============================================

print("\n" + "=" * 50)
print("FIXING POSITION COLUMN")
print("=" * 50)

if "position" in df.columns:
    df["position"] = pd.to_numeric(df["position"], errors="coerce")
    df["position"] = df["position"].fillna(df["position"].median())
    df["position"] = df["position"].astype(int)

print("✅ Position column cleaned")

# ============================================
# PART 8: STANDARDIZE PLATFORM COLUMN
# ============================================

print("\n" + "=" * 50)
print("STANDARDIZING PLATFORM COLUMN")
print("=" * 50)

if "platform" in df.columns:
    df["platform"] = df["platform"].astype(str)
    df["platform"] = df["platform"].str.strip()
    df["platform"] = df["platform"].str.title()  # Amazon, Walmart, etc.
    df["platform"] = df["platform"].replace("Nan", "Unknown")
    df["platform"] = df["platform"].fillna("Unknown")

print("✅ Platform column standardized")
print("Unique platforms:", df["platform"].unique().tolist())

# ============================================
# PART 9: CLEAN TITLE COLUMN
# ============================================

print("\n" + "=" * 50)
print("CLEANING TITLE COLUMN")
print("=" * 50)

if "title" in df.columns:
    df["title"] = df["title"].astype(str)
    df["title"] = df["title"].str.strip()
    # Remove special noise characters
    df["title"] = df["title"].str.replace(r"[!@#$%^&*]{2,}", "", regex=True)
    df["title"] = df["title"].str.title()  # Title Case

print("✅ Title column cleaned")

# ============================================
# PART 10: FIX DELIVERY COLUMN
# ============================================

print("\n" + "=" * 50)
print("FIXING DELIVERY COLUMN")
print("=" * 50)

if "delivery" in df.columns:
    df["delivery"] = df["delivery"].astype(str)
    df["delivery"] = df["delivery"].str.strip()
    df["delivery"] = df["delivery"].fillna("Unknown")
    df["delivery"] = df["delivery"].replace("nan", "Unknown")
    df["delivery"] = df["delivery"].replace("None", "Unknown")

print("✅ Delivery column cleaned")

# ============================================
# PART 11: REMOVE DUPLICATES
# ============================================

print("\n" + "=" * 50)
print("REMOVING DUPLICATES")
print("=" * 50)

before = df.shape[0]
df = df.drop_duplicates(subset=["title", "price"], keep="first")
after = df.shape[0]

print(f"✅ Removed {before - after} duplicate rows")
print(f"   Rows before: {before}, Rows after: {after}")

# ============================================
# PART 12: REMOVE INVALID PRICES
# ============================================

print("\n" + "=" * 50)
print("REMOVING INVALID PRICES")
print("=" * 50)

before = df.shape[0]
df = df[df["price"] > 0]  # Remove zero or negative prices
after = df.shape[0]

print(f"✅ Removed {before - after} rows with invalid prices")

# ============================================
# PART 13: HANDLE PRICE OUTLIERS
# ============================================

print("\n" + "=" * 50)
print("HANDLING PRICE OUTLIERS")
print("=" * 50)

Q1 = df["price"].quantile(0.25)
Q3 = df["price"].quantile(0.75)
IQR = Q3 - Q1
upper_limit = Q3 + 3 * IQR

before = df.shape[0]
df = df[df["price"] <= upper_limit]
after = df.shape[0]

print(f"✅ Removed {before - after} extreme price outliers")
print(f"   Price range now: ${df['price'].min():.2f} - ${df['price'].max():.2f}")

# ============================================
# PART 14: FILL REMAINING MISSING VALUES
# ============================================

print("\n" + "=" * 50)
print("FILLING REMAINING MISSING VALUES")
print("=" * 50)

df["price"] = df["price"].fillna(df["price"].median())
df["raw_price"] = df["raw_price"].fillna(df["price"])
df["rating"] = df["rating"].fillna(df["rating"].median())
df["reviews"] = df["reviews"].fillna(0)
df["keyword"] = df["keyword"].fillna("Unknown")

print("✅ Remaining missing values filled")

# ============================================
# PART 15: FINAL CHECK
# ============================================

print("\n" + "=" * 50)
print("FINAL DATASET INFO")
print("=" * 50)

print(f"Final Shape: {df.shape[0]} rows, {df.shape[1]} columns")
print("\nRemaining Missing Values:")
print(df.isnull().sum())

# ============================================
# PART 16: SAVE CLEANED DATA
# ============================================

df.to_csv("../data/cleaned_data.csv", index=False)

print("\n💾 Cleaned data saved to: data/cleaned_data.csv")
print("✅ STEP 3 COMPLETE!")