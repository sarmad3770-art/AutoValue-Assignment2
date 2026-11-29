# AutoValue — Used Car Price Prediction

A first-stage Streamlit dashboard prototype for a Machine Learning regression project. Assignment 2 focuses on the interactive dashboard, database-backed authentication, and GitHub-ready project structure. **The price estimator is simulated and no ML model is trained in this version.**

## Project objective
Estimate the resale price of a used car using features such as brand, manufacturing year, mileage, fuel type, and transmission. The final project can include preprocessing, EDA, model training, evaluation, and real predictions.

## Dataset
`data/sample_cars.csv` contains a small illustrative dataset for demonstrating charts and dashboard functionality. It is not a suitable final training dataset. For the final project, select and cite a larger public dataset from Kaggle, UCI, or another reliable repository.

## Features
- Signup and login with input validation
- SQLite user database
- Passwords hashed with PBKDF2-HMAC-SHA256 and unique random salts
- Login required before accessing dashboard pages
- Dashboard metrics, charts, and sample data table
- Rule-based simulated price estimator
- Separate Python modules and dependency file

## Run on Windows
Use the virtual environment created in Lab 8 if available. Open a terminal in this folder and run:

```powershell
# If using your Lab 8 environment, activate its Scripts\activate.bat/Activate.ps1 first.
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
streamlit run app.py
```

Streamlit will show a local URL, usually `http://localhost:8501`.

## Files
- `app.py` — application entry point and page navigation
- `auth.py` — signup, password hashing, and login verification
- `database.py` — SQLite connection and table initialization
- `dashboard.py` — metrics, charts, and sample data view
- `data/sample_cars.csv` — illustrative records
- `requirements.txt` — Python dependencies
- `.gitignore` — excludes local database, secrets, and virtual environments

## Security notes
Passwords are not stored as plain text. The local `users.db` file contains account records and is ignored by Git. Do not commit real user records, credentials, `.env` files, or a virtual environment. This is a classroom prototype; production authentication requires additional security hardening.

## Demo account
Create your own account using the Signup tab when the app starts. There is no hard-coded default password.
