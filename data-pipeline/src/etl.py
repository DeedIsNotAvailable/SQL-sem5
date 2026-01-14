from src.get_dataset import get_dataset
from src.load_data_to_db import load_data_to_db
from src.fill_structured_table import fill_structured_table
from config import db_params
from datetime import date

def etl():
    df = get_dataset(100000)
    load_data_to_db(df, db_params, 't_sql_source_unstructured')
    fill_structured_table(db_params, date(2025, 1, 1), date(2026, 1, 1))