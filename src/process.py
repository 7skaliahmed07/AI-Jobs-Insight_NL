import pandas as pd
import spacy
from .utils import normalize_text

nlp = spacy.load("en_core_web_sm")

SKILL_KEYWORDS = [
    "python","sql","pandas","numpy","scikit-learn","sklearn","tensorflow",
    "pytorch","docker","airflow","tableau","powerbi","nlp","deep learning",
    "etl","postgresql","aws","gcp","azure","machine learning","data engineer",
]


def load_from_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path,on_bad_lines="skip")
    return df


def clean_df(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["title"] = df["title"].fillna("").astype(str)
    df["description"] = df["description"].fillna("").astype(str)
    df["company"] = df["company"].fillna("").astype(str)
    df["location"] = df["location"].fillna("").astype(str)
    df["description_clean"] = df["description"].apply(normalize_text)
    return df


def extract_skills(text: str) -> list:
    text = normalize_text(text)
    found = []
    for kw in SKILL_KEYWORDS:
        if kw in text:
            found.append(kw)
    return list(sorted(set(found)))


def add_skill_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["skills"] = df["description_clean"].apply(extract_skills)
    df["skill_count"] = df["skills"].apply(len)
    return df