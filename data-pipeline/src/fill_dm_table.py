from sqlalchemy import create_engine, text
import pandas as pd

def fill_dm_table(db_params, start_date, end_date):
    engine = create_engine(f"postgresql://{db_params['user']}:{db_params['password']}@{db_params['host']}:{db_params['port']}/{db_params['database']}")
    
    sql_query = """
    SELECT 
        order_id,
        order_date,
        restaurant,
        city,
        order_amount,
        delivery_time,
        payment_method,
        menu_item,
        rating,
        discount,
        restaurant_id,
        city_id,
        payment_method_id,
        menu_item_id
    FROM s_sql_dds.v_dm_task
    WHERE order_date BETWEEN :start_date AND :end_date
    ORDER BY order_id, order_date
    """

    with engine.connect() as connection:
            result = connection.execute(text(sql_query), {"start_date": start_date, "end_date": end_date})
            df = pd.DataFrame(result.fetchall(), columns=result.keys())
    
    return df
    