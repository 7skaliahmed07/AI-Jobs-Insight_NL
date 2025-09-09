# src/db.py
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, Float
from sqlalchemy.sql import select
from pathlib import Path


DB_PATH = Path(__file__).resolve().parents[1] / "data.db"
ENGINE = create_engine(f"sqlite:///{DB_PATH}", echo=False, future=True)
metadata = MetaData()


jobs = Table(
    "jobs",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("title", String),
    Column("company", String),
    Column("location", String),
    Column("description", String),
    Column("salary", Float, nullable=True),
    )


def init_db():
    metadata.create_all(ENGINE)


def insert_jobs(df):
    with ENGINE.begin() as conn:
        conn.execute(jobs.delete())  
        conn.execute(jobs.insert(), df.to_dict(orient="records"))


def read_jobs():
    with ENGINE.connect() as conn:
        res = conn.execute(select(jobs))
        rows = [dict(r._mapping) for r in res]
        return rows