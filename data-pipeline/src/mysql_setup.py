from sqlalchemy import create_engine, text

def create_mysql_table(mysql_params):
    engine = create_engine(f"mysql+mysqlconnector://{mysql_params['user']}:{mysql_params['password']}@{mysql_params['host']}:{mysql_params['port']}/{mysql_params['database']}")
    
    sql_query = """
    CREATE TABLE IF NOT EXISTS t_dm_task_mysql (
        order_id INT,
        order_date DATE,
        restaurant VARCHAR(100),
        city VARCHAR(100),
        order_amount DECIMAL(10, 2),
        delivery_time INT,
        payment_method VARCHAR(100),
        menu_item VARCHAR(100),
        rating INT,
        discount INT,
        restaurant_id INT,
        city_id INT,
        payment_method_id INT,
        menu_item_id INT,
        load_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        PRIMARY KEY (order_id, order_date)
    );
    """

    with engine.connect() as connection:
            connection.execute(text(sql_query))
            connection.commit()
