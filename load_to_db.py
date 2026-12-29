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

# อ่านไฟล์ SQL ออกมาเป็นข้อความ
with open("star_schema.sql", encoding="utf-8") as f:
    schema_sql = f.read()

# รัน SQL ทั้งไฟล์ (begin = สำเร็จค่อยบันทึก ถ้าพังจะย้อนกลับทั้งชุด)
with engine.begin() as conn:
    conn.exec_driver_sql(schema_sql)

# ตรวจว่า fact_sales มีแถวครบ
with engine.connect() as conn:
    print("fact_sales:", conn.execute(text("SELECT COUNT(*) FROM fact_sales")).scalar())