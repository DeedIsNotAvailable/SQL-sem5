from src.fill_dm_table import fill_dm_table
from sqlalchemy import create_engine
import pandas as pd

def transfer_data_to_mysql(pg_db_params, mysql_params, start_date, end_date):

    df = fill_dm_table(pg_db_params, start_date, end_date)
    engine = create_engine(f"mysql+mysqlconnector://{mysql_params['user']}:{mysql_params['password']}@{mysql_params['host']}:{mysql_params['port']}/{mysql_params['database']}")
    rows_loaded = df.to_sql('t_dm_task_mysql', engine, if_exists='append', index=False)
    
    return rows_loaded
