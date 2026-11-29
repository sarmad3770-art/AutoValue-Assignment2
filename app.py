import streamlit as st
import pandas as pd
from auth import create_user, verify_user
from database import init_db
from dashboard import show_dashboard

st.set_page_config(page_title="AutoValue | Used Car Price", page_icon="🚘", layout="wide")
init_db()

if "user" not in st.session_state:
    st.session_state.user = None


def login_screen():
    st.title("🚘 AutoValue")
    st.subheader("Used Car Price Prediction")
    st.write("Sign in to explore the dashboard and estimate a used car's sample market value.")
    login_tab, signup_tab = st.tabs(["Login", "Create account"])

    with login_tab:
        with st.form("login_form"):
            email = st.text_input("Email", placeholder="you@example.com")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login", use_container_width=True)
        if submitted:
            ok, message, user = verify_user(email, password)
            if ok:
                st.session_state.user = user
                st.rerun()
            st.error(message)

    with signup_tab:
        with st.form("signup_form"):
            name = st.text_input("Full name")
            email = st.text_input("Email address", placeholder="you@example.com")
            password = st.text_input("Create password", type="password")
            confirm = st.text_input("Confirm password", type="password")
            submitted = st.form_submit_button("Create account", use_container_width=True)
        if submitted:
            if password != confirm:
                st.error("Passwords do not match.")
            else:
                ok, message = create_user(name, email, password)
                if ok:
                    st.success(message + " You can now log in.")
                else:
                    st.error(message)


if st.session_state.user is None:
    login_screen()
else:
    with st.sidebar:
        st.success(f"Signed in as {st.session_state.user['name']}")
        page = st.radio("Navigation", ["Dashboard", "Price Estimator", "About Project"])
        if st.button("Logout", use_container_width=True):
            st.session_state.user = None
            st.rerun()

    if page == "Dashboard":
        show_dashboard()
    elif page == "Price Estimator":
        st.title("🚗 Sample Price Estimator")
        st.caption("Assignment prototype: output is simulated; no ML model is trained yet.")
        col1, col2 = st.columns(2)
        with col1:
            brand = st.selectbox("Car brand", ["Toyota", "Honda", "Suzuki", "Kia", "Hyundai", "Other"])
            year = st.slider("Manufacturing year", 2000, 2026, 2018)
            mileage = st.number_input("Mileage (km)", min_value=0, max_value=500000, value=70000, step=5000)
        with col2:
            fuel = st.selectbox("Fuel type", ["Petrol", "Diesel", "Hybrid", "Electric"])
            transmission = st.selectbox("Transmission", ["Automatic", "Manual"])
            engine = st.selectbox("Engine capacity", ["660 cc", "1000 cc", "1300 cc", "1500 cc", "1800 cc", "2000+ cc"])
        if st.button("Estimate sample price", type="primary", use_container_width=True):
            brand_base = {"Toyota": 2200000, "Honda": 2100000, "Suzuki": 1100000, "Kia": 2500000, "Hyundai": 2300000, "Other": 1500000}[brand]
            age = max(0, 2026 - year)
            mileage_penalty = min(mileage * 2.0, 900000)
            fuel_bonus = {"Petrol": 0, "Diesel": 100000, "Hybrid": 350000, "Electric": 500000}[fuel]
            transmission_bonus = 120000 if transmission == "Automatic" else 0
            engine_bonus = {"660 cc": -150000, "1000 cc": 0, "1300 cc": 120000, "1500 cc": 250000, "1800 cc": 400000, "2000+ cc": 550000}[engine]
            estimate = max(250000, brand_base - age * 85000 - mileage_penalty + fuel_bonus + transmission_bonus + engine_bonus)
            st.metric("Simulated estimated price", f"PKR {estimate:,.0f}")
            st.info("This is a rule-based demo value for Assignment 2, not a trained machine-learning prediction.")

    else:
        st.title("About AutoValue")
        st.write("AutoValue is an initial dashboard prototype for a used-car price regression project.")
        st.markdown("**Problem:** estimate a used car's resale price from vehicle features.\n\n**ML task:** Regression.\n\n**Dataset:** small illustrative CSV included in this project; a larger public dataset will be selected for the final model.\n\n**Current stage:** authentication, database, dashboard navigation, charts and simulated price output. Model training is planned for the final project.")
