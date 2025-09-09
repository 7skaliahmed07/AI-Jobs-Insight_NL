from src.process import clean_df, add_skill_columns
import pandas as pd

def test_clean_and_skills():
    df = pd.DataFrame([{"id":1, "title":"Data Scientist","company":"A","location":"Amsterdam","description":"Python, SQL and pandas."}])
    df2 = clean_df(df)
    df3 = add_skill_columns(df2)
    assert "description_clean" in df3.columns
    assert isinstance(df3.iloc[0]["skills"], list)