CREATE OR REPLACE FUNCTION s_sql_dds.fn_etl_data_load(
    p_start_date DATE,
    p_end_date DATE
)
RETURNS VOID AS $$
BEGIN
    INSERT INTO s_sql_dds.t_sql_source_structured (
        order_id,
        order_date,
        restaurant,
        city,
        order_amount,
        delivery_time,
        payment_method,
        menu_item,
        rating,
        discount
    )
    SELECT DISTINCT ON (REPLACE(order_id, '.0', '')::INTEGER)
        CASE 
        	WHEN order_id IS NOT NULL
			THEN REPLACE(order_id, '.0', '')::INTEGER
            ELSE NULL
        END AS order_id,
        
        CASE 
            WHEN order_date IS NOT NULL
                 AND order_date::DATE BETWEEN '2025-01-01' AND '2026-01-01'
            THEN order_date::DATE
            ELSE NULL
        END AS order_date,
        
        CASE 
            WHEN restaurant = 'Empty' THEN NULL
            ELSE restaurant
        END AS restaurant,
        
        CASE 
            WHEN city IS NULL
            THEN NULL
            ELSE city
        END AS city,
        
        CASE 
            WHEN order_amount::DECIMAL(10, 2) BETWEEN 150.00 AND 2500.00 
            THEN order_amount::DECIMAL(10, 2)
            ELSE NULL
        END AS order_amount,
        
        CASE 
            WHEN delivery_time IS NOT NULL
				 AND delivery_time ~ '^\d+\.0$'
                 AND REPLACE(delivery_time, '.0', '')::INTEGER BETWEEN 15 AND 120
            THEN REPLACE(delivery_time, '.0', '')::INTEGER
            ELSE NULL
        END AS delivery_time,
        
        CASE 
            WHEN payment_method IS NULL 
                 OR payment_method IN ('###', '___', '---', 'Empty')
            THEN NULL
            ELSE TRIM(payment_method)
        END AS payment_method,
        
        CASE 
            WHEN menu_item IS NULL 
                 OR menu_item = 'Empty'
            THEN NULL
            WHEN menu_item LIKE '%xxx' THEN REPLACE(menu_item, 'xxx', '')
            ELSE TRIM(menu_item)
        END AS menu_item,
        
        CASE 
            WHEN rating IS NOT NULL
            THEN REPLACE(rating, '.0', '')::INTEGER
            ELSE NULL
        END AS rating,
        
        CASE 
            WHEN discount::TEXT = 'Empty' THEN 0
            WHEN discount ~ '^\d+$' 
                 AND discount::INTEGER IN (0, 5, 10, 15, 20, 30, 50)
            THEN discount::INTEGER
            ELSE NULL
        END AS discount
        
    FROM s_sql_dds.t_sql_source_unstructured
    WHERE order_id IS NOT NULL
      AND order_date IS NOT NULL
      AND order_date::DATE BETWEEN p_start_date AND p_end_date
    ORDER BY REPLACE(order_id, '.0', '')::INTEGER, order_date DESC;
    
    DELETE FROM s_sql_dds.t_sql_source_structured
    WHERE order_id IS NULL 
       OR order_date IS NULL 
       OR restaurant IS NULL
       OR city IS NULL
       OR order_amount IS NULL
       OR delivery_time IS NULL
       OR payment_method IS NULL
       OR menu_item IS NULL;
END;
$$ LANGUAGE plpgsql;