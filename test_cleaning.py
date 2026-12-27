import pandas as pd
from cleaning import add_row_type, combine_sheets ,add_amount, add_item_type  # ยืมฟังก์ชันมาตรวจ

def test_add_row_type():
    # ตารางจิ๋ว 5 แถวตำแหน่งเดียวกัน = แถวเดียวกัน
    df = pd.DataFrame({
        "Invoice":  ["100", "C101", "A102", "C103", "104"],
        "Quantity": [2,     -1,     1,      1,      3],
        "Price":    [5.0,   5.0,    -50.0,  5.0,    0.0],
    })

    result = add_row_type(df)   # ให้ฟังก์ชันติดป้าย

    # เฉลยที่รู้อยู่แล้ว
    expected = ["sale", "cancel", "adjustment", "unknown", "free_or_unknown"]

    # assert = ยืนยันว่าต้องจริง ถ้าไม่จริง testจะfail
    assert result["RowType"].tolist() == expected
    python -m pytest -v
def test_combine_sheets():
    # ชีต 1 จิ๋ว: วันที่ 1, 2, 3
    sheet1 = pd.DataFrame({
        "Invoice": ["A", "B", "C"],
        "InvoiceDate": pd.to_datetime(["2010-12-01", "2010-12-02", "2010-12-03"]),
    })
    # ชีต 2 จิ๋ว: วันที่ 3, 4 (ใบ C ซ้ำกับชีต 1)
    sheet2 = pd.DataFrame({
        "Invoice": ["C", "D"],
        "InvoiceDate": pd.to_datetime(["2010-12-03", "2010-12-04"]),
    })

    result = combine_sheets(sheet1, sheet2)

    # ใบ C ต้องมีครั้งเดียว
    assert result["Invoice"].tolist() == ["A", "B", "C", "D"]

def test_add_amount():
    # 2 แถว: ขาย 1 แถว คืน 1 แถว
    df = pd.DataFrame({"Quantity": [2, -1], "Price": [5.0, 4.0]})

    result = add_amount(df)

    # 2 x 5 = 10 และ -1 x 4 = -4
    assert result["Amount"].tolist() == [10.0, -4.0]


def test_add_item_type():
    # ตัวแทนของแต่ละกลุ่ม ใส่ m ตัวเล็กไว้ลองด้วย
    df = pd.DataFrame({
        "StockCode": ["85048", "POST", "AMAZONFEE", "gift_0001_20", "m", "TEST001"],
    })

    result = add_item_type(df)

    expected = ["product", "shipping", "fee", "gift_card", "manual", "test"]
    assert result["ItemType"].tolist() == expected