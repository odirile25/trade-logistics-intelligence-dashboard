from sqlalchemy import text
from database_connection import engine
from transform import transform_data

def load_data():
     """
    Loads the transformed logistics dataset into PostgreSQL.
    """

     df = transform_data()
     df.to_sql(
          name="shipments",
        con=engine,
        if_exists="replace",
        index=False
     )

     print(f" Loaded {len(df)} rows into the 'shipments' table")

     #verify the number if rows in PostgresSQL

     with engine.connect() as connection:
          row_count = connection.execute( text ("SELECT COUNT(*) FROM shipments;")).scalar()

     print(f"PostgreSQL table contains {row_count} rows")

if __name__ == "__main__":
    load_data()