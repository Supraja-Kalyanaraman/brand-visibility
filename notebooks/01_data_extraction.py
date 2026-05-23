# ============================================
# STEP 1: DATA EXTRACTION FROM SERPAPI
# ============================================

import os
import pandas as pd
import requests
from dotenv import load_dotenv

# ---- Load API Key from .env file ----
load_dotenv(dotenv_path="../.env")
API_KEY = os.getenv("SERPAPI_KEY")

if API_KEY:
    print("API Key Loaded Successfully!")
else:
    print("API Key NOT found. Check your .env file!")

# ---- Keywords to Search ----
KEYWORDS = [
    "iPhone",
    "Samsung Galaxy",
    "laptop"
]


print(f"\n Will search for {len(KEYWORDS)} keywords")

# ---- Function to Get Products from API ----
def extract_products(keyword, api_key):
    
    print(f"\n Searching for: {keyword}")
    
    url = "https://serpapi.com/search"
    
    params = {
        "engine": "google_shopping",
        "q": keyword,
        "api_key": api_key,
        "num": 20,
        "gl": "us",
        "hl": "en"
    }
    
    response = requests.get(url, params=params)
    
    if response.status_code != 200:
        print(f"Error: {response.status_code}")
        return []
    
    data = response.json()
    results = data.get("shopping_results", [])
    
    products = []
    
    for item in results:
        product = {
            "keyword":   keyword,
            "title":     item.get("title"),
            "price":     item.get("extracted_price"),
            "raw_price": item.get("extracted_price"),
            "rating":    item.get("rating"),
            "reviews":   item.get("reviews"),
            "platform":  item.get("source"),
            "position":  item.get("position"),
            "delivery":  item.get("delivery"),
            "link":      item.get("link"),
            "thumbnail": item.get("thumbnail")
        }
        products.append(product)
    
    print(f"Found {len(products)} products for '{keyword}'")
    return products

# ---- Run Extraction for All Keywords ----
all_products = []

for keyword in KEYWORDS:
    products = extract_products(keyword, API_KEY)
    all_products.extend(products)

print(f"\n Total products extracted: {len(all_products)}")

# ---- Convert to DataFrame ----
df = pd.DataFrame(all_products)

print("\nPreview of extracted data:")
print(df.head())

print(f"\n Shape: {df.shape[0]} rows, {df.shape[1]} columns")

# ---- Save to CSV ----
df.to_csv("../data/raw_api_data.csv", index=False)

print("\n💾 Data saved to: data/raw_api_data.csv")
print(" STEP 1 COMPLETE!")