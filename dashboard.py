from pathlib import Path
import pandas as pd
import streamlit as st

DATA_PATH = Path(__file__).resolve().parent / "data" / "sample_cars.csv"


def show_dashboard():
    st.title("📊 AutoValue Dashboard")
    st.caption("A first-stage dashboard prototype for used-car price analysis.")
    df = pd.read_csv(DATA_PATH)
    c1, c2, c3 = st.columns(3)
    c1.metric("Sample cars", f"{len(df):,}")
    c2.metric("Average sample price", f"PKR {df['price_pkr'].mean():,.0f}")
    c3.metric("Average model year", f"{df['year'].mean():.0f}")

    left, right = st.columns(2)
    with left:
        st.subheader("Price by brand")
        brand_prices = df.groupby("brand")["price_pkr"].mean().sort_values(ascending=False)
        st.bar_chart(brand_prices)
    with right:
        st.subheader("Price vs. mileage")
        st.scatter_chart(df, x="mileage_km", y="price_pkr", color="brand")

    st.subheader("Sample dataset")
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.caption("Illustrative sample records only; replace with a suitable public dataset for final EDA and training.")
