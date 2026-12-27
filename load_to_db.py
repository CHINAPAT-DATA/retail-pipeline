import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from cleaning import load_data, clean_data

# อ่านค่าจากไฟล์ .env
load_dotenv()

# ประกอบที่อยู่ของฐานข้อมูล
url = URL.create(
    "postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME"),
)

# engine = ตัวจัดการการเชื่อมต่อ
engine = create_engine(url)

# อ่านและทำความสะอาด
df = clean_data(load_data("online_retail_II.xlsx"))

# ชื่อคอลัมน์เป็นตัวเล็ก และเปลี่ยนเว้นวรรคเป็น _
df.columns = df.columns.str.lower().str.replace(" ", "_")

# ส่งเข้าตาราง sales
df.to_sql("sales", engine, if_exists="replace", index=False, chunksize=10_000)

# นับแถวในฐานข้อมูล
with engine.connect() as conn:
    print(conn.execute(text("SELECT COUNT(*) FROM sales")).scalar())