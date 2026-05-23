# ============================================
# STREAMLIT DASHBOARD - BRAND VISIBILITY
# ============================================

import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# ============================================
# PAGE CONFIG
# ============================================

st.set_page_config(
    page_title="Brand Visibility Dashboard",
    page_icon="📊",
    layout="wide"
)

# ============================================
# LOAD DATA FROM SQL
# ============================================

@st.cache_data
def load_data():
    conn = sqlite3.connect("../database/brand_data.db")
    df = pd.read_sql("SELECT * FROM products", conn)
    conn.close()
    return df

df = load_data()

# ============================================
# SIDEBAR FILTERS
# ============================================

st.sidebar.title("🔍 Filters")

# Brand filter
all_brands = ["All"] + sorted(df["brand"].dropna().unique().tolist())
selected_brand = st.sidebar.selectbox("Brand", all_brands)

# Platform filter
all_platforms = ["All"] + sorted(df["platform"].dropna().unique().tolist())
selected_platform = st.sidebar.selectbox("Platform", all_platforms)

# Keyword filter
all_keywords = ["All"] + sorted(df["keyword"].dropna().unique().tolist())
selected_keyword = st.sidebar.selectbox("Keyword", all_keywords)

# Price Range filter
all_price_ranges = ["All"] + sorted(df["price_range"].dropna().unique().tolist())
selected_price_range = st.sidebar.selectbox("Price Range", all_price_ranges)

# Rating Range filter
min_rating, max_rating = st.sidebar.slider(
    "Rating Range", 0.0, 5.0, (0.0, 5.0), step=0.1
)

# ============================================
# APPLY FILTERS
# ============================================

filtered_df = df.copy()

if selected_brand != "All":
    filtered_df = filtered_df[filtered_df["brand"] == selected_brand]

if selected_platform != "All":
    filtered_df = filtered_df[filtered_df["platform"] == selected_platform]

if selected_keyword != "All":
    filtered_df = filtered_df[filtered_df["keyword"] == selected_keyword]

if selected_price_range != "All":
    filtered_df = filtered_df[filtered_df["price_range"] == selected_price_range]

filtered_df = filtered_df[
    (filtered_df["rating"] >= min_rating) &
    (filtered_df["rating"] <= max_rating)
]

# ============================================
# TABS
# ============================================

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "📈 Overview",
    "🏷️ Brand Insights",
    "💰 Pricing Analysis",
    "🏪 Platform Analysis",
    "👁️ Visibility & Ranking",
    "🔎 Product Explorer"
])

# ============================================
# TAB 1: OVERVIEW
# ============================================

with tab1:
    st.title("📈 Overview")

    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Products", len(filtered_df))
    col2.metric("Avg Price", f"₹{filtered_df['price'].mean():,.0f}")
    col3.metric("Avg Rating", f"{filtered_df['rating'].mean():.2f}")
    col4.metric("Total Reviews", f"{filtered_df['reviews'].sum():,}")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        # Price Distribution
        fig = px.histogram(
            filtered_df, x="price", nbins=30,
            title="Price Distribution",
            color_discrete_sequence=["steelblue"]
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Products per Keyword
        keyword_counts = filtered_df["keyword"].value_counts().reset_index()
        keyword_counts.columns = ["keyword", "count"]
        fig = px.bar(
            keyword_counts, x="keyword", y="count",
            title="Products per Keyword",
            color_discrete_sequence=["coral"]
        )
        st.plotly_chart(fig, use_container_width=True)

    # Platform Share Pie Chart
    platform_counts = filtered_df["platform"].value_counts().reset_index()
    platform_counts.columns = ["platform", "count"]
    fig = px.pie(
        platform_counts.head(8),
        names="platform", values="count",
        title="Platform Share"
    )
    st.plotly_chart(fig, use_container_width=True)

# ============================================
# TAB 2: BRAND INSIGHTS
# ============================================

with tab2:
    st.title("🏷️ Brand Insights")

    # KPI Cards
    top_brand = filtered_df["brand"].value_counts().idxmax() if len(filtered_df) > 0 else "N/A"
    avg_vis = filtered_df["visibility_score"].mean()

    col1, col2 = st.columns(2)
    col1.metric("Top Brand", top_brand)
    col2.metric("Avg Visibility Score", f"{avg_vis:.2f}")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        # Brand vs Product Count
        brand_counts = filtered_df["brand"].value_counts().reset_index()
        brand_counts.columns = ["brand", "count"]
        fig = px.bar(
            brand_counts.head(10), x="brand", y="count",
            title="Brand vs Product Count",
            color_discrete_sequence=["green"]
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Brand vs Avg Rating
        brand_rating = filtered_df.groupby("brand")["rating"].mean().reset_index()
        brand_rating.columns = ["brand", "avg_rating"]
        brand_rating = brand_rating.sort_values("avg_rating", ascending=False).head(10)
        fig = px.bar(
            brand_rating, x="brand", y="avg_rating",
            title="Brand vs Avg Rating",
            color_discrete_sequence=["teal"]
        )
        st.plotly_chart(fig, use_container_width=True)

    # Top Brands in Top 10 Positions
    top10_brands = filtered_df[filtered_df["position"] <= 10]["brand"].value_counts().reset_index()
    top10_brands.columns = ["brand", "count"]
    fig = px.bar(
        top10_brands, x="brand", y="count",
        title="Brands in Top 10 Positions",
        color_discrete_sequence=["gold"]
    )
    st.plotly_chart(fig, use_container_width=True)

# ============================================
# TAB 3: PRICING ANALYSIS
# ============================================

with tab3:
    st.title("💰 Pricing Analysis")

    # KPI Cards
    col1, col2, col3 = st.columns(3)
    col1.metric("Avg Price", f"₹{filtered_df['price'].mean():,.0f}")
    col2.metric("Max Price", f"₹{filtered_df['price'].max():,.0f}")
    discounted_pct = (filtered_df["discount_pct"] > 0).sum() / len(filtered_df) * 100 if len(filtered_df) > 0 else 0
    col3.metric("% Discounted", f"{discounted_pct:.1f}%")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        # Price vs Ranking
        fig = px.scatter(
            filtered_df, x="price", y="position",
            title="Price vs Ranking",
            color="brand",
            opacity=0.6
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Price vs Rating
        fig = px.scatter(
            filtered_df, x="price", y="rating",
            title="Price vs Rating",
            color="brand",
            opacity=0.6
        )
        st.plotly_chart(fig, use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        # Price Range Distribution
        price_range_counts = filtered_df["price_range"].value_counts().reset_index()
        price_range_counts.columns = ["price_range", "count"]
        fig = px.bar(
            price_range_counts, x="price_range", y="count",
            title="Price Range Distribution",
            color_discrete_sequence=["orange"]
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Discount % by Brand
        brand_discount = filtered_df.groupby("brand")["discount_pct"].mean().reset_index()
        brand_discount.columns = ["brand", "avg_discount"]
        brand_discount = brand_discount.sort_values("avg_discount", ascending=False).head(10)
        fig = px.bar(
            brand_discount, x="brand", y="avg_discount",
            title="Avg Discount % by Brand",
            color_discrete_sequence=["red"]
        )
        st.plotly_chart(fig, use_container_width=True)

# ============================================
# TAB 4: PLATFORM ANALYSIS
# ============================================

with tab4:
    st.title("🏪 Platform Analysis")

    # KPI Cards
    total_platforms = filtered_df["platform"].nunique()
    best_platform = filtered_df.groupby("platform")["rating"].mean().idxmax() if len(filtered_df) > 0 else "N/A"
    cheapest_platform = filtered_df.groupby("platform")["price"].mean().idxmin() if len(filtered_df) > 0 else "N/A"

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Platforms", total_platforms)
    col2.metric("Best Platform (Rating)", best_platform)
    col3.metric("Cheapest Platform", cheapest_platform)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        # Platform vs Product Count
        plat_counts = filtered_df["platform"].value_counts().reset_index()
        plat_counts.columns = ["platform", "count"]
        fig = px.bar(
            plat_counts.head(8), x="platform", y="count",
            title="Platform vs Product Count",
            color_discrete_sequence=["purple"]
        )
        fig.update_xaxes(tickangle=45)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Platform vs Avg Rating
        plat_rating = filtered_df.groupby("platform")["rating"].mean().reset_index()
        plat_rating.columns = ["platform", "avg_rating"]
        plat_rating = plat_rating.sort_values("avg_rating", ascending=False).head(8)
        fig = px.bar(
            plat_rating, x="platform", y="avg_rating",
            title="Platform vs Avg Rating",
            color_discrete_sequence=["indigo"]
        )
        fig.update_xaxes(tickangle=45)
        st.plotly_chart(fig, use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        # Platform vs Avg Price
        plat_price = filtered_df.groupby("platform")["price"].mean().reset_index()
        plat_price.columns = ["platform", "avg_price"]
        plat_price = plat_price.sort_values("avg_price", ascending=False).head(8)
        fig = px.bar(
            plat_price, x="platform", y="avg_price",
            title="Platform vs Avg Price",
            color_discrete_sequence=["brown"]
        )
        fig.update_xaxes(tickangle=45)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Platform vs Avg Position
        plat_pos = filtered_df.groupby("platform")["position"].mean().reset_index()
        plat_pos.columns = ["platform", "avg_position"]
        plat_pos = plat_pos.sort_values("avg_position").head(8)
        fig = px.bar(
            plat_pos, x="platform", y="avg_position",
            title="Platform vs Avg Position",
            color_discrete_sequence=["pink"]
        )
        fig.update_xaxes(tickangle=45)
        st.plotly_chart(fig, use_container_width=True)

# ============================================
# TAB 5: VISIBILITY & RANKING
# ============================================

with tab5:
    st.title("👁️ Visibility & Ranking")

    # KPI Cards
    avg_position = filtered_df["position"].mean()
    avg_vis_score = filtered_df["visibility_score"].mean()
    top10_pct = (filtered_df["position"] <= 10).sum() / len(filtered_df) * 100 if len(filtered_df) > 0 else 0

    col1, col2, col3 = st.columns(3)
    col1.metric("Avg Position", f"{avg_position:.1f}")
    col2.metric("Avg Visibility Score", f"{avg_vis_score:.2f}")
    col3.metric("Products in Top 10 %", f"{top10_pct:.1f}%")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        # Ranking Distribution
        fig = px.histogram(
            filtered_df, x="position", nbins=20,
            title="Ranking Distribution",
            color_discrete_sequence=["steelblue"]
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Rating vs Ranking
        fig = px.scatter(
            filtered_df, x="rating", y="position",
            title="Rating vs Ranking",
            color="brand", opacity=0.6
        )
        st.plotly_chart(fig, use_container_width=True)

    # Reviews vs Ranking Bubble Chart
    fig = px.scatter(
        filtered_df, x="reviews", y="position",
        size="visibility_score", color="brand",
        title="Reviews vs Ranking (Bubble Chart)",
        opacity=0.6
    )
    st.plotly_chart(fig, use_container_width=True)

    # Visibility Score by Brand
    vis_brand = filtered_df.groupby("brand")["visibility_score"].mean().reset_index()
    vis_brand.columns = ["brand", "avg_visibility"]
    vis_brand = vis_brand.sort_values("avg_visibility", ascending=False)
    fig = px.bar(
        vis_brand, x="brand", y="avg_visibility",
        title="Visibility Score by Brand",
        color_discrete_sequence=["gold"]
    )
    st.plotly_chart(fig, use_container_width=True)

# ============================================
# TAB 6: PRODUCT EXPLORER
# ============================================

with tab6:
    st.title("🔎 Product Explorer")

    # KPI Cards
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Products", len(filtered_df))
    col2.metric("Avg Price", f"₹{filtered_df['price'].mean():,.0f}")
    col3.metric("Avg Rating", f"{filtered_df['rating'].mean():.2f}")

    st.divider()

    # Search by title
    search = st.text_input("🔍 Search by Product Title")

    explorer_df = filtered_df.copy()

    if search:
        explorer_df = explorer_df[
            explorer_df["title"].str.contains(search, case=False, na=False)
        ]

    # Show sortable table
    st.dataframe(
        explorer_df[[
            "title", "brand", "price", "rating",
            "reviews", "platform", "position", "discount_pct"
        ]].sort_values("position"),
        use_container_width=True,
        height=400
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        # Rating vs Price scatter
        fig = px.scatter(
            explorer_df, x="price", y="rating",
            color="brand", title="Rating vs Price",
            opacity=0.7
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Reviews vs Ranking bubble
        fig = px.scatter(
            explorer_df, x="reviews", y="position",
            size="visibility_score", color="brand",
            title="Reviews vs Ranking",
            opacity=0.7
        )
        st.plotly_chart(fig, use_container_width=True)