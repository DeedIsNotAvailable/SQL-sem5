CREATE SCHEMA IF NOT EXISTS s_sql_dds;

CREATE TABLE IF NOT EXISTS s_sql_dds.t_sql_source_unstructured (
    order_id VARCHAR(100),
    order_date VARCHAR(100),
    restaurant VARCHAR(100),
    city VARCHAR(100),
    order_amount VARCHAR(100),
    delivery_time VARCHAR(100),
    payment_method VARCHAR(100),
    menu_item VARCHAR(100),
    rating VARCHAR(100),
    discount VARCHAR(100)
);