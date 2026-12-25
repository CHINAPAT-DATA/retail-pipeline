import pandas as pd


def add_amount(df):
    df = df.copy()          # ทำสำเนาจะได้ไม่ไปแก้ตารางต้นฉบับ
    df["Amount"] = df["Quantity"] * df["Price"] 
    return df               # ส่งตารางที่มีคอลัมน์ใหม่กลับไป
def add_row_type(df):
    """ติดป้ายว่าแต่ละแถวเป็นรายการประเภทไหน"""
    df = df.copy()

    # เงื่อนไขพื้นฐาน (ได้ True/False ทีละแถว)
    is_cancel = df["Invoice"].astype(str).str.startswith("C")   # ใบยกเลิกไหม
    is_negative = df["Quantity"] < 0                            # จำนวนติดลบไหม

    df["RowType"] = "sale"                          # ตั้งต้น: ทุกแถวเป็น sale
    df.loc[is_cancel & is_negative, "RowType"] = "cancel"   #มีCและติดลบ = ยกเลิก
    df.loc[is_cancel & ~is_negative, "RowType"] = "unknown" #มีcไม่ติดลบ
    is_negative_price = df["Price"] < 0
    df.loc[~is_cancel & (is_negative | is_negative_price), "RowType"] = "adjustment"
    is_free = df["Price"] == 0      # ราคาเท่ากับ 0 ไหม
    # ไม่มีCและราคา 0 และจำนวนมากกว่า 0
    df.loc[~is_cancel & is_free & (df["Quantity"] > 0), "RowType"] = "free_or_unknown"
    return df
if __name__ == "__main__":
    sample = pd.read_excel("online_retail_II.xlsx", nrows=1000)

    result = add_amount(sample)      # ด่าน 1: เพิ่มยอดเงิน
    result = add_row_type(result)    # ด่าน 2: ติดป้าย (ส่งผลจากด่าน 1 ต่อมา)

    print(result["RowType"].value_counts())   # แต่ละป้ายมีกี่แถว
    cols = ["Invoice", "Quantity", "Price", "Amount", "RowType"]

    # หยิบตัวอย่างป้ายละ 3 แถว
    print(result.groupby("RowType").head(3)[cols])