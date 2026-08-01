from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from dotenv import load_dotenv
from pathlib import Path

import os

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

DATABASE_URL = (
    f"postgresql://{os.getenv('DB_USER')}:"
    f"{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:"
    f"{os.getenv('DB_PORT')}/"
    f"{os.getenv('DB_NAME')}"
)
engine = create_engine(DATABASE_URL)

#This will only run when the file is executed directly
if __name__ == "__main__":

    try:
        with engine.connect() as connection:
            version = connection.execute(text("SELECT version();")).scalar()
            print("Connected successfully")
            print(version)

    except Exception as e:
        print(f"Connection failed{e}")