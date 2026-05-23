# ============================================
# STEP 2: LOAD, MERGE & PREVIEW BOTH DATASETS
# ============================================

import pandas as pd

# ============================================
# PART 1: LOAD BOTH DATASETS
# ============================================

print("=" * 50)
print("LOADING DATASETS")
print("=" * 50)

# Load API data (from Step 1)
df_api = pd.read_csv("../data/raw_api_data.csv")
print(f"\nAPI Data loaded: {df_api.shape[0]} rows, {df_api.shape[1]} columns")

# Load dirty CSV dataset
df_dirty = pd.read_csv("../data/brand_dirty_dataset.csv")
print(f" Dirty CSV loaded: {df_dirty.shape[0]} rows, {df_dirty.shape[1]} columns")

# ============================================
# PART 2: PREVIEW BOTH DATASETS
# ============================================

print("\n" + "=" * 50)
print("API DATASET - First 3 rows:")
print("=" * 50)
print(df_api.head(3))

print("\n" + "=" * 50)
print("DIRTY DATASET - First 3 rows:")
print("=" * 50)
print(df_dirty.head(3))

print("\n" + "=" * 50)
print("API DATASET - Column Names:")
print("=" * 50)
print(df_api.columns.tolist())

print("\n" + "=" * 50)
print("DIRTY DATASET - Column Names:")
print("=" * 50)
print(df_dirty.columns.tolist())

# ============================================
# PART 3: ALIGN COLUMN NAMES
# ============================================

print("\n" + "=" * 50)
print("ALIGNING COLUMN NAMES")
print("=" * 50)

# Lowercase all column names in both datasets
df_api.columns = df_api.columns.str.lower().str.strip()
df_dirty.columns = df_dirty.columns.str.lower().str.strip()

print("All column names lowercased and trimmed")

# Rename dirty dataset columns to match API dataset
# (We rename so both have same column names before merging)
df_dirty.rename(columns={
    "product_title": "title",
    "product_price": "price",
    "original_price": "raw_price",
    "user_rating": "rating",
    "num_reviews": "reviews",
    "source": "platform",
    "rank": "position",
    "shipping": "delivery",
    "product_link": "link",
    "image": "thumbnail",
    "search_keyword": "keyword"
}, inplace=True)

print( "Column names aligned")

# ============================================
# PART 4: KEEP ONLY COMMON COLUMNS
# ============================================

# Standard columns we want in final dataset
standard_columns = [
    "keyword", "title", "price", "raw_price",
    "rating", "reviews", "platform", "position",
    "delivery", "link", "thumbnail"
]

# Only keep columns that exist in each dataframe
api_cols = [c for c in standard_columns if c in df_api.columns]
dirty_cols = [c for c in standard_columns if c in df_dirty.columns]

df_api = df_api[api_cols]
df_dirty = df_dirty[dirty_cols]

print(f"\nAPI dataset columns kept:   {api_cols}")
print(f"Dirty dataset columns kept: {dirty_cols}")

# ============================================
# PART 5: MERGE BOTH DATASETS
# ============================================

print("\n" + "=" * 50)
print("MERGING DATASETS")
print("=" * 50)

df_merged = pd.concat([df_api, df_dirty], ignore_index=True)

print(f"\n Merged dataset shape: {df_merged.shape[0]} rows, {df_merged.shape[1]} columns")

print("\nFirst 5 rows of merged dataset:")
print(df_merged.head())

# ============================================
# PART 6: SAVE MERGED DATASET
# ============================================

df_merged.to_csv("../data/merged_data.csv", index=False)

print("\nMerged data saved to: data/merged_data.csv")
print("STEP 2 COMPLETE!")