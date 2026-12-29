import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

from cleaning import load_data, clean_data

load_dotenv()

# โฟลเดอร์ที่ไฟล์นี้อยู่ ใช้หาไฟล์อื่นให้เจอ ไม่ว่าจะสั่งรันจากที่ไหน
FOLDER = Path(__file__).parent


def get_engine():
    """สร้างตัวเชื่อมต่อฐานข้อมูล"""
    url = URL.create(
        "postgresql+psycopg2",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        database=os.getenv("DB_NAME"),
    )
    return create_engine(url)


def load_sales():
    """Task 3 1: อ่าน Excel ทำความสะอาด โหลดเข้าตาราง sales"""
    df = clean_data(load_data(FOLDER / "online_retail_II.xlsx"))
    df.columns = df.columns.str.lower().str.replace(" ", "_")
    df.to_sql("sales", get_engine(), if_exists="replace", index=False, chunksize=10_000)


def build_star_schema():
    """Task 2: สร้าง dim และ fact จากไฟล์ SQL"""
    schema_sql = (FOLDER / "star_schema.sql").read_text(encoding="utf-8")
    with get_engine().begin() as conn:
        conn.exec_driver_sql(schema_sql)


def check_rows():
    """Task 3: sales กับ fact_sales ต้องมีแถวเท่ากัน"""
    with get_engine().connect() as conn:
        sales = conn.execute(text("SELECT COUNT(*) FROM sales")).scalar()
        fact = conn.execute(text("SELECT COUNT(*) FROM fact_sales")).scalar()
    print("sales:", sales, "fact_sales:", fact)
    if sales != fact:
        raise ValueError("จำนวนแถวไม่เท่ากัน")   # สั่งให้งานนี้ fail


# รันไฟล์นี้ตรง ๆ = ทำ 3 งานตามลำดับ
if __name__ == "__main__":
    load_sales()
    build_star_schema()
    check_rows()