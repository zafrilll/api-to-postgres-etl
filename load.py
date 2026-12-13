
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

from extract import extract_data, transform_data


# ==========================================
# 1. DATABASE CONFIGURATION
# ==========================================

load_dotenv()

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "manufacturing_db")
DB_USER = os.getenv("DB_USER", "dataengineer")
DB_PASSWORD = os.getenv("DB_PASSWORD")

if not DB_PASSWORD:
    raise ValueError("DB_PASSWORD is missing from .env")


# ==========================================
# 2. DATABASE CONNECTION
# ==========================================

DATABASE_URL = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL)


# ==========================================
# 3. LOAD DATA USING UPSERT
# ==========================================

def load_data(df):

    print("\nConnecting to PostgreSQL...")

    insert_query = text("""
        INSERT INTO api_posts (
            "userId",
            id,
            title,
            body
        )
        VALUES (
            :userId,
            :id,
            :title,
            :body
        )
        ON CONFLICT (id)
        DO UPDATE SET
            "userId" = EXCLUDED."userId",
            title = EXCLUDED.title,
            body = EXCLUDED.body;
    """)

    records = df.to_dict(orient="records")

    with engine.begin() as connection:

        result = connection.execute(
            insert_query,
            records
        )

    print(f"Successfully processed {len(records)} records")
    print(f"Database affected rows: {result.rowcount}")


# ==========================================
# 4. VERIFY DATABASE RECORDS
# ==========================================

def verify_data():

    print("\nVerifying database records...")

    with engine.connect() as connection:

        result = connection.execute(text("""
            SELECT
                COUNT(*) AS total_records,
                COUNT(DISTINCT id) AS unique_ids
            FROM api_posts;
        """))

        row = result.fetchone()

    print(f"Total records: {row.total_records}")
    print(f"Unique IDs: {row.unique_ids}")


# ==========================================
# 5. MAIN EXECUTION
# ==========================================

if __name__ == "__main__":

    try:

        print("Starting ETL pipeline...")

        # EXTRACT
        posts = extract_data()

        if not posts:
            raise ValueError("No data extracted. Pipeline stopped.")

        # TRANSFORM
        df = transform_data(posts)

        # LOAD
        load_data(df)

        # VERIFY
        verify_data()

        print("\nETL pipeline completed successfully!")

    except Exception as error:

        print(f"\nPipeline failed: {error}")
        raise

    finally:

        engine.dispose()
