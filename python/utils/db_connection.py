from sqlalchemy import create_engine


SERVER = r"localhost\SQLEXPRESS"
DATABASE = "DigitalCommerceDW"
DRIVER = "ODBC Driver 17 for SQL Server"


def get_engine():

    connection_string = (
        f"mssql+pyodbc://@{SERVER}/{DATABASE}"
        f"?driver={DRIVER.replace(' ', '+')}"
        "&trusted_connection=yes"
    )

    return create_engine(connection_string)