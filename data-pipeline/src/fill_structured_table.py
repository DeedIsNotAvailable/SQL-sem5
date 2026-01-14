from sqlalchemy import create_engine, text

def fill_structured_table(db_params, start_date, end_date):
    engine = create_engine(f"postgresql://{db_params['user']}:{db_params['password']}@{db_params['host']}:{db_params['port']}/{db_params['database']}")
    
    sql_query = text("SELECT s_sql_dds.fn_etl_data_load(:start_date, :end_date);")
    
    with engine.connect() as connection:
        connection.execute(sql_query, {"start_date": start_date, "end_date": end_date})
        connection.commit()