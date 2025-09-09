
import streamlit as st
import pandas as pd
from src.generate_sample_data import SAMPLE
from src.process import load_from_csv, clean_df, add_skill_columns
from src.db import init_db, insert_jobs, read_jobs
from src.model import train_and_save, load_model, predict
from pathlib import Path

st.set_page_config(page_title="Job Market Insights — Netherlands", layout="wide")

st.title("Job Market Insights — Netherlands")

DATA_CSV = Path(__file__).resolve().parent / "sample_data" / "jobs_large_sample.csv"
# DATA_CSV = Path(__file__).resolve().parent / "sample_data" / "jobs_sample_nl.csv"

# init DB
init_db()

st.sidebar.header("Data")
if st.sidebar.button("Re-load sample data into DB"):
    df = load_from_csv(DATA_CSV)
    df = clean_df(df)
    df = add_skill_columns(df)
    insert_jobs(df)
    st.sidebar.success("Loaded sample data into local DB")
5
rows = read_jobs()
if len(rows) == 0:
    st.info("No jobs in database. Click 'Re-load sample data into DB' in the sidebar to populate an example dataset.")
else:
    df = pd.DataFrame(rows)
    df = clean_df(df)
    df = add_skill_columns(df)

    st.sidebar.header("Model")
    if st.sidebar.button("Train / Retrain model"):
        print(f"Dataset size: {len(df)} rows")
        res = train_and_save(df)
        print(f"==>> res: {res}")
        st.sidebar.success(f"Trained model — accuracy: {res['accuracy']:.2f}")

    st.header("Overview")
    left, right = st.columns([2,1])
    with left:
        st.subheader("Jobs table")
        st.dataframe(df[["id","title","company","location","skills","salary"]])

        st.subheader("Top skills")
        skills_series = df.explode("skills")["skills"].value_counts().dropna()
        if not skills_series.empty:
            st.bar_chart(skills_series)
        else:
            st.write("No skills extracted yet — try loading sample data and training the model.")

    with right:
        st.subheader("Predict job title from description")
        input_text = st.text_area("Paste a job description here:")
        if st.button("Predict"):
            try:
                model = load_model()
                if model is None:
                    st.warning("Model not found. Train the model first using the sidebar.")
                else:
                    pred = model.predict([input_text])[0]
                    st.success(f"Predicted job title: {pred}")
            except Exception as e:
                st.error(f"Prediction failed: {e}")

    st.subheader("Search & filter")
    city = st.selectbox("Filter by location", options=["All"] + sorted(df["location"].unique().tolist()))
    if city != "All":
        st.dataframe(df[df["location"] == city][["id","title","company","skills","salary"]])

    st.markdown("---")
    st.write("_App built with Python, spaCy, scikit-learn and Streamlit. Source code is open._")

