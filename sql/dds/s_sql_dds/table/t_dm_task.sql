CREATE TABLE IF NOT EXISTS s_sql_dds.t_dm_task (
    order_id INTEGER,
    order_date DATE,
    restaurant VARCHAR(100),
    city VARCHAR(100),
    order_amount DECIMAL(10, 2),
    delivery_time INTEGER,
    payment_method VARCHAR(100),
    menu_item VARCHAR(100),
    rating INTEGER,
    discount INTEGER,
    
    restaurant_id INT,
    city_id INT,
    payment_method_id INT,
    menu_item_id INT
);