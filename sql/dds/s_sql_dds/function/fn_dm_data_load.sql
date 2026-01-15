CREATE OR REPLACE FUNCTION s_sql_dds.fn_dm_data_load(
    start_dt DATE,
    end_dt DATE
)
RETURNS VOID AS $$
BEGIN
    INSERT INTO s_sql_dds.t_restaurant (name)
    SELECT DISTINCT restaurant
    FROM s_sql_dds.t_sql_source_structured
    WHERE restaurant IS NOT NULL
    ON CONFLICT (name) DO NOTHING;
    
    INSERT INTO s_sql_dds.t_city (name)
    SELECT DISTINCT city
    FROM s_sql_dds.t_sql_source_structured
    WHERE city IS NOT NULL
    ON CONFLICT (name) DO NOTHING;
    
    INSERT INTO s_sql_dds.t_payment_method (name)
    SELECT DISTINCT payment_method
    FROM s_sql_dds.t_sql_source_structured
    WHERE payment_method IS NOT NULL
    ON CONFLICT (name) DO NOTHING;
    
    INSERT INTO s_sql_dds.t_menu_item (name)
    SELECT DISTINCT menu_item
    FROM s_sql_dds.t_sql_source_structured
    WHERE menu_item IS NOT NULL
    ON CONFLICT (name) DO NOTHING;

    INSERT INTO s_sql_dds.t_dm_task (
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
    )
    SELECT
        s.order_id,
        s.order_date,
        s.restaurant,
        s.city,
        s.order_amount,
        s.delivery_time,
        s.payment_method,
        s.menu_item,
        s.rating,
        s.discount,
        
        r.id AS restaurant_id,
        c.id AS city_id,
        pm.id AS payment_method_id,
        mi.id AS menu_item_id

    FROM s_sql_dds.t_sql_source_structured s
    
    LEFT JOIN s_sql_dds.t_restaurant r ON r.name = s.restaurant
    LEFT JOIN s_sql_dds.t_city c ON c.name = s.city
    LEFT JOIN s_sql_dds.t_payment_method pm ON pm.name = s.payment_method
    LEFT JOIN s_sql_dds.t_menu_item mi ON mi.name = s.menu_item

    WHERE s.order_date BETWEEN start_dt AND end_dt;
END;
$$ LANGUAGE plpgsql;