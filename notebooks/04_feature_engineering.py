# ============================================
# STEP 4: FEATURE ENGINEERING
# ============================================

import pandas as pd
import numpy as np

# ============================================
# PART 1: LOAD CLEANED DATA
# ============================================

print("=" * 50)
print("LOADING CLEANED DATASET")
print("=" * 50)

df = pd.read_csv("../data/cleaned_data.csv")
print(f"✅ Loaded: {df.shape[0]} rows, {df.shape[1]} columns")

# ============================================
# PART 2: EXTRACT BRAND FROM TITLE
# ============================================

print("\n" + "=" * 50)
print("EXTRACTING BRAND FROM TITLE")
print("=" * 50)

# Known brands list to match against title
KNOWN_BRANDS = [
    "Apple", "Samsung", "Nike", "Sony", "Dell",
    "HP", "Lenovo", "Asus", "Acer", "Microsoft",
    "Google", "OnePlus", "Motorola", "LG", "Bose",
    "Adidas", "Puma", "Reebok", "Beats", "JBL",
    "Logitech", "Anker", "Xiaomi", "Realme", "Vivo"
]

def extract_brand(title):
    title_lower = str(title).lower()
    for brand in KNOWN_BRANDS:
        if brand.lower() in title_lower:
            return brand
    # If no known brand found, use first word of title
    return str(title).split()[0] if pd.notna(title) else "Unknown"

df["brand"] = df["title"].apply(extract_brand)

print("✅ Brand column created")
print("Sample brands found:")
print(df["brand"].value_counts().head(10))

# ============================================
# PART 3: VISIBILITY SCORE
# ============================================

print("\n" + "=" * 50)
print("CREATING VISIBILITY SCORE")
print("=" * 50)

# Higher position = lower visibility
# Position 1 = highest visibility score (100)
# Formula: visibility_score = (1 / position) * 100

df["visibility_score"] = (1 / df["position"]) * 100
df["visibility_score"] = df["visibility_score"].round(2)

print("✅ Visibility score created")
print(f"   Max score: {df['visibility_score'].max()}")
print(f"   Min score: {df['visibility_score'].min()}")

# ============================================
# PART 4: PRICE RANGE CATEGORIES
# ============================================

print("\n" + "=" * 50)
print("CREATING PRICE RANGE CATEGORIES")
print("=" * 50)

def categorize_price(price):
    if price <= 50:
        return "Budget"
    elif price <= 200:
        return "Mid-Range"
    elif price <= 500:
        return "Premium"
    else:
        return "Luxury"

df["price_range"] = df["price"].apply(categorize_price)

print("✅ Price range column created")
print("Price range distribution:")
print(df["price_range"].value_counts())

# ============================================
# PART 5: DISCOUNT PERCENTAGE
# ============================================

print("\n" + "=" * 50)
print("CALCULATING DISCOUNT PERCENTAGE")
print("=" * 50)

# discount % = ((raw_price - price) / raw_price) * 100
df["discount_pct"] = ((df["raw_price"] - df["price"]) / df["raw_price"]) * 100
df["discount_pct"] = df["discount_pct"].round(2)

# If discount is negative or NaN, set to 0
df["discount_pct"] = df["discount_pct"].clip(lower=0)
df["discount_pct"] = df["discount_pct"].fillna(0)

print("✅ Discount percentage column created")
print(f"   Products with discount: {(df['discount_pct'] > 0).sum()}")
print(f"   Max discount: {df['discount_pct'].max()}%")

# ============================================
# PART 6: PREVIEW NEW COLUMNS
# ============================================

print("\n" + "=" * 50)
print("PREVIEW OF NEW COLUMNS")
print("=" * 50)

print(df[["title", "brand", "price", "price_range",
          "discount_pct", "position", "visibility_score"]].head(10))

# ============================================
# PART 7: FINAL SHAPE
# ============================================

print("\n" + "=" * 50)
print("FINAL DATASET INFO")
print("=" * 50)

print(f"Final Shape: {df.shape[0]} rows, {df.shape[1]} columns")
print(f"Columns: {df.columns.tolist()}")

# ============================================
# PART 8: SAVE FINAL DATASET
# ============================================

df.to_csv("../data/final_data.csv", index=False)

print("\n💾 Final data saved to: data/final_data.csv")
print("✅ STEP 4 COMPLETE!")