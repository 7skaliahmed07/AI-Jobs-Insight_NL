from src.generate_sample_data import SAMPLE
from src.process import clean_df, add_skill_columns
from src.model import train_and_save, load_model
import pandas as pd

def test_train():
    df = pd.DataFrame(SAMPLE)
    df = clean_df(df)
    df = add_skill_columns(df)
    res = train_and_save(df)
    assert "accuracy" in res
    m = load_model()
    assert m is not None