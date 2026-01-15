CREATE OR REPLACE VIEW s_sql_dds.v_dm_task AS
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
FROM s_sql_dds.t_dm_task;