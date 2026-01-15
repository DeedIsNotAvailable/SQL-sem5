from config import db_params, mysql_params
from src.mysql_setup import create_mysql_table
from src.transfer_to_mysql import transfer_data_to_mysql

def run_data_pipeline(start_date, end_date):

    create_mysql_table(mysql_params)
    rows_transferred = transfer_data_to_mysql(db_params, mysql_params, start_date, end_date)

    return rows_transferred
