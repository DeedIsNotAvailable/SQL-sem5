CREATE TABLE IF NOT EXISTS s_sql_dds.t_payment_method (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE
);