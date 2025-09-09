# src/generate_sample_data.py
import pandas as pd
from pathlib import Path


SAMPLE = [
{"id":1,"title":"Data Scientist","company":"Acme BV","location":"Amsterdam","description":"Machine learning, Python, SQL. Experience with sklearn and deployment.","salary":65000},
{"id":2,"title":"Data Engineer","company":"DataWorks","location":"Rotterdam","description":"ETL, Airflow, Python, PostgreSQL, cloud experience.","salary":60000},
{"id":3,"title":"Machine Learning Engineer","company":"NeoTech","location":"Utrecht","description":"Deep learning, PyTorch, model serving, Docker.","salary":70000},
{"id":4,"title":"Business Intelligence Analyst","company":"InsightCo","location":"The Hague","description":"SQL, Tableau, stakeholder communication.","salary":52000},
{"id":5,"title":"Data Analyst","company":"NumbersNL","location":"Eindhoven","description":"Python, pandas, Excel, visualization.","salary":48000},
]


OUT = Path(__file__).resolve().parents[1] / "sample_data" / "jobs_sample_nl.csv"
OUT.parent.mkdir(parents=True, exist_ok=True)


pd.DataFrame(SAMPLE).to_csv(OUT, index=False)
print(f"Wrote sample data to {OUT}")