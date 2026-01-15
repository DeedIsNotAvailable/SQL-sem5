from src.run_data_pipeline import run_data_pipeline
from src.etl import etl
from datetime import date

def main():
    etl()
    run_data_pipeline(date(2025, 1, 1), date(2026, 1, 1))

main()