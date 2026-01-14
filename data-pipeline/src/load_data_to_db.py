import psycopg2
from sqlalchemy import create_engine

def load_data_to_db(df, db_params, table_name):
    engine = create_engine(f"postgresql://{db_params['user']}:{db_params['password']}@{db_params['host']}:{db_params['port']}/{db_params['database']}")
    df.to_sql(table_name, engine, schema='s_sql_dds', if_exists='append', index=False)
