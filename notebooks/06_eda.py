# ============================================
# STEP 6: EXPLORATORY DATA ANALYSIS (EDA)
# ============================================

import pandas as pd
import numpy as np
import sqlite3
import matplotlib
matplotlib.use("Agg")  # Non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ============================================
# SETUP
# ============================================

# Create folder to save charts
os.makedirs("../data/eda_charts", exist_ok=True)

# Connect to database
conn = sqlite3.connect("../database/brand_data.db")
df = pd.read_sql("SELECT * FROM products", conn)
conn.close()

print(f"✅ Loaded {df.shape[0]} rows from database")
print("=" * 50)

sns.set_theme(style="whitegrid")

# ============================================
# GENERAL MARKET ANALYSIS
# ============================================

print("\n🟦 GENERAL MARKET ANALYSIS")
print("=" * 50)

# Q1: Total products per keyword
print("\nQ1: Products per Keyword:")
print(df["keyword"].value_counts())

# Q2: Overall average price
print(f"\nQ2: Overall Average Price: {df['price'].mean():.2f}")

# Q3: Price distribution
plt.figure(figsize=(10, 5))
sns.histplot(df["price"], bins=30, color="steelblue")
plt.title("Q3: Price Distribution")
plt.xlabel("Price")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("../data/eda_charts/q3_price_distribution.png")
plt.close()
print("✅ Q3 chart saved")

# Q4: Average rating
print(f"\nQ4: Overall Average Rating: {df['rating'].mean():.2f}")

# Q5: Reviews distribution
print(f"\nQ5: Reviews - Min: {df['reviews'].min()}, Max: {df['reviews'].max()}, Mean: {df['reviews'].mean():.0f}")

# ============================================
# BRAND ANALYSIS
# ============================================

print("\n🟩 BRAND ANALYSIS")
print("=" * 50)

# Q6: Most frequent brand
print("\nQ6: Most Frequent Brands:")
print(df["brand"].value_counts().head(10))

# Q7: Brand with highest avg visibility score
print("\nQ7: Brand - Avg Visibility Score:")
brand_vis = df.groupby("brand")["visibility_score"].mean().sort_values(ascending=False)
print(brand_vis.head(10))

# Q8: Average position per brand
print("\nQ8: Avg Position per Brand:")
print(df.groupby("brand")["position"].mean().sort_values().head(10))

# Q9: Brands in top 10 positions
top10 = df[df["position"] <= 10]
print("\nQ9: Brands in Top 10 Positions:")
print(top10["brand"].value_counts().head(10))

# Q10: Highest avg rating per brand
print("\nQ10: Highest Avg Rating per Brand:")
print(df.groupby("brand")["rating"].mean().sort_values(ascending=False).head(10))

# Chart: Brand vs Product Count
plt.figure(figsize=(12, 5))
df["brand"].value_counts().head(10).plot(kind="bar", color="green")
plt.title("Brand vs Product Count")
plt.xlabel("Brand")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("../data/eda_charts/brand_product_count.png")
plt.close()
print("✅ Brand chart saved")

# ============================================
# PRICING ANALYSIS
# ============================================

print("\n🟨 PRICING ANALYSIS")
print("=" * 50)

# Q11: Price distribution across brands
print("\nQ11: Avg Price per Brand:")
print(df.groupby("brand")["price"].mean().sort_values(ascending=False).head(10))

# Q12: Price range distribution
print("\nQ12: Price Range Distribution:")
print(df["price_range"].value_counts())

# Q13: Price vs Position
corr = df["price"].corr(df["position"])
print(f"\nQ13: Correlation between Price and Position: {corr:.2f}")

# Q14: Average price per platform
print("\nQ14: Avg Price per Platform:")
print(df.groupby("platform")["price"].mean().sort_values(ascending=False).head(10))

# Q15: Highest priced product per keyword
print("\nQ15: Highest Price per Keyword:")
print(df.groupby("keyword")["price"].max())

# Chart: Price Range Distribution
plt.figure(figsize=(8, 5))
df["price_range"].value_counts().plot(kind="bar", color="orange")
plt.title("Price Range Distribution")
plt.xlabel("Price Range")
plt.ylabel("Count")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("../data/eda_charts/price_range_distribution.png")
plt.close()
print("✅ Price range chart saved")

# ============================================
# DISCOUNT ANALYSIS
# ============================================

print("\n🟥 DISCOUNT ANALYSIS")
print("=" * 50)

# Q16: % products with discount
discounted = (df["discount_pct"] > 0).sum()
print(f"\nQ16: Products with Discount: {discounted} ({discounted/len(df)*100:.1f}%)")

# Q17: Discounted vs ranking
print("\nQ17: Avg Position - Discounted vs Non-Discounted:")
print(df.groupby(df["discount_pct"] > 0)["position"].mean())

# Q18: Brand with highest avg discount
print("\nQ18: Avg Discount per Brand:")
print(df.groupby("brand")["discount_pct"].mean().sort_values(ascending=False).head(10))

# Q19: Platform with highest avg discount
print("\nQ19: Avg Discount per Platform:")
print(df.groupby("platform")["discount_pct"].mean().sort_values(ascending=False).head(10))

# Q20: Discount vs Rating correlation
corr2 = df["discount_pct"].corr(df["rating"])
print(f"\nQ20: Correlation between Discount and Rating: {corr2:.2f}")

# ============================================
# PLATFORM ANALYSIS
# ============================================

print("\n🟪 PLATFORM ANALYSIS")
print("=" * 50)

# Q21: Platform with most products
print("\nQ21: Products per Platform:")
print(df["platform"].value_counts().head(10))

# Q22: Platform with highest avg rating
print("\nQ22: Avg Rating per Platform:")
print(df.groupby("platform")["rating"].mean().sort_values(ascending=False).head(10))

# Q23: Platform with lowest avg price
print("\nQ23: Avg Price per Platform (Lowest):")
print(df.groupby("platform")["price"].mean().sort_values().head(10))

# Q24: Avg position per platform
print("\nQ24: Avg Position per Platform:")
print(df.groupby("platform")["position"].mean().sort_values().head(10))

# Q25: Brands per platform
print("\nQ25: Top Brands per Platform:")
print(df.groupby(["platform", "brand"]).size().reset_index(name="count").sort_values("count", ascending=False).head(10))

# Chart: Platform vs Product Count
plt.figure(figsize=(12, 5))
df["platform"].value_counts().head(8).plot(kind="bar", color="purple")
plt.title("Platform vs Product Count")
plt.xlabel("Platform")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("../data/eda_charts/platform_product_count.png")
plt.close()
print("✅ Platform chart saved")

# ============================================
# VISIBILITY & RANKING ANALYSIS
# ============================================

print("\n🟫 VISIBILITY & RANKING ANALYSIS")
print("=" * 50)

# Q26: Position distribution
print("\nQ26: Position Distribution:")
print(df["position"].describe())

# Q27: Highest visibility score products
print("\nQ27: Top 5 Highest Visibility Score Products:")
print(df[["title", "brand", "visibility_score"]].sort_values("visibility_score", ascending=False).head(5))

# Q28: Rating vs Position correlation
corr3 = df["rating"].corr(df["position"])
print(f"\nQ28: Correlation between Rating and Position: {corr3:.2f}")

# Q29: Reviews vs Position correlation
corr4 = df["reviews"].corr(df["position"])
print(f"\nQ29: Correlation between Reviews and Position: {corr4:.2f}")

# Q30: Top ranking products analysis
print("\nQ30: Top 10 Ranked Products:")
print(df[df["position"] <= 10][["title", "brand", "price", "rating", "reviews"]].head(10))

# Chart: Rating vs Position scatter
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="rating", y="position", alpha=0.5, color="red")
plt.title("Rating vs Position")
plt.xlabel("Rating")
plt.ylabel("Position")
plt.tight_layout()
plt.savefig("../data/eda_charts/rating_vs_position.png")
plt.close()
print("✅ Rating vs Position chart saved")

# ============================================
# DONE
# ============================================

print("\n" + "=" * 50)
print("✅ ALL 30 EDA QUESTIONS ANSWERED!")
print("📁 Charts saved in: data/eda_charts/")
print("✅ STEP 6 COMPLETE!")