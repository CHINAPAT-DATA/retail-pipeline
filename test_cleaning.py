import pandas as pd
from cleaning import add_row_type   # ยืมฟังก์ชันมาตรวจ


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