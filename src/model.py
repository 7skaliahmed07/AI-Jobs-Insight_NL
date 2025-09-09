from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib
import pandas as pd
from pathlib import Path

MODEL_OUT = Path(__file__).resolve().parents[1] / "model.joblib"


# Map job titles into broader categories
def map_category(title: str) -> str:
    title = title.lower()
    if "data scientist" in title:
        return "Data Scientist"
    elif "ml engineer" in title or "machine learning" in title or "ai engineer" in title:
        return "Machine Learning Engineer"
    elif "data engineer" in title:
        return "Data Engineer"
    elif "analyst" in title and "bi" in title:
        return "BI Analyst"
    elif "analyst" in title:
        return "Data Analyst"
    else:
        return "Other"


def train_and_save(df: pd.DataFrame):
    df = df.copy()

    # Ensure description_clean is populated
    if "description_clean" not in df.columns or df["description_clean"].isna().all():
        df["description_clean"] = (
            df["description"]
            .fillna("No description available")
            .astype(str)
            .str.strip()
        )

    # Drop empty descriptions
    df = df[df["description_clean"].notna() & (df["description_clean"] != "")]
    if len(df) < 10:
        raise ValueError("Not enough samples to train. Check if descriptions are loading correctly.")

    # Map categories
    df["category"] = df["title"].astype(str).apply(map_category)

    X = df["description_clean"].values
    y = df["category"].values

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # Logistic Regression with TF-IDF
    pipe = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), max_features=3000)),
        ("clf", LogisticRegression(max_iter=200, class_weight="balanced"))
    ])

    pipe.fit(X_train, y_train)
    preds = pipe.predict(X_test)

    acc = accuracy_score(y_test, preds)
    report = classification_report(y_test, preds, zero_division=0)

    # Save model
    joblib.dump(pipe, MODEL_OUT)
    
    return {
        "accuracy": float(acc),
        "report": report,
        "model_path": str(MODEL_OUT)
    }


def load_model():
    if MODEL_OUT.exists():
        return joblib.load(MODEL_OUT)
    return None


def predict(text: str):
    model = load_model()
    if model is None:
        raise RuntimeError("Model not trained. Run train_and_save first.")
    return model.predict([text])[0]



