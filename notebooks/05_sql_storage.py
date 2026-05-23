# ============================================
# STEP 5: SQL DATABASE STORAGE
# ============================================

import pandas as pd
import sqlite3
import os

# ============================================
# PART 1: LOAD FINAL DATA
# ============================================

print("=" * 50)
print("LOADING FINAL DATASET")
print("=" * 50)

df = pd.read_csv("../data/final_data.csv")
print(f"✅ Loaded: {df.shape[0]} rows, {df.shape[1]} columns")

# ============================================
# PART 2: CONNECT TO SQLITE DATABASE
# ============================================

print("\n" + "=" * 50)
print("CONNECTING TO DATABASE")
print("=" * 50)

# This creates a database file in your database folder
db_path = "../database/brand_data.db"
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print(f"✅ Connected to database: {db_path}")

# ============================================
# PART 3: SAVE DATA TO SQL TABLE
# ============================================

print("\n" + "=" * 50)
print("SAVING DATA TO SQL TABLE")
print("=" * 50)

# This creates a table called 'products' and inserts all rows
df.to_sql("products", conn, if_exists="replace", index=False)

print(f"✅ Data saved to 'products' table")
print(f"   Total rows inserted: {len(df)}")

# ============================================
# PART 4: VERIFY DATA IN DATABASE
# ============================================

print("\n" + "=" * 50)
print("VERIFYING DATA IN DATABASE")
print("=" * 50)

# Check total rows
cursor.execute("SELECT COUNT(*) FROM products")
count = cursor.fetchone()[0]
print(f"✅ Total rows in database: {count}")

# Preview first 5 rows
print("\nFirst 5 rows from database:")
result = pd.read_sql("SELECT * FROM products LIMIT 5", conn)
print(result)

# ============================================
# PART 5: RUN SAMPLE SQL QUERIES
# ============================================

print("\n" + "=" * 50)
print("SAMPLE SQL QUERIES")
print("=" * 50)

# Query 1: Count products per platform
print("\n📊 Products per Platform:")
q1 = pd.read_sql("""
    SELECT platform, COUNT(*) as total_products
    FROM products
    GROUP BY platform
    ORDER BY total_products DESC
""", conn)
print(q1)

# Query 2: Average price per brand
print("\n📊 Average Price per Brand:")
q2 = pd.read_sql("""
    SELECT brand, ROUND(AVG(price), 2) as avg_price
    FROM products
    GROUP BY brand
    ORDER BY avg_price DESC
    LIMIT 10
""", conn)
print(q2)

# Query 3: Top 5 highest rated products
print("\n📊 Top 5 Highest Rated Products:")
q3 = pd.read_sql("""
    SELECT title, brand, rating, platform
    FROM products
    ORDER BY rating DESC
    LIMIT 5
""", conn)
print(q3)

# Query 4: Average visibility score per brand
print("\n📊 Average Visibility Score per Brand:")
q4 = pd.read_sql("""
    SELECT brand, ROUND(AVG(visibility_score), 2) as avg_visibility
    FROM products
    GROUP BY brand
    ORDER BY avg_visibility DESC
    LIMIT 10
""", conn)
print(q4)

# Query 5: Products with discount
print("\n📊 Products with Highest Discount:")
q5 = pd.read_sql("""
    SELECT title, brand, price, discount_pct
    FROM products
    WHERE discount_pct > 0
    ORDER BY discount_pct DESC
    LIMIT 5
""", conn)
print(q5)

# ============================================
# PART 6: CLOSE CONNECTION
# ============================================

conn.close()
print("\n✅ Database connection closed")
print("💾 Database saved to: database/brand_data.db")
print("✅ STEP 5 COMPLETE!")