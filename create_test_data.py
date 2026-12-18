import os
from openpyxl import Workbook

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.join(PROJECT_ROOT, "test_data", "TestData.xlsx")

def main():
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    wb = Workbook()
    ws = wb.active
    ws.title = "Credentials"
    ws["A1"], ws["B1"] = "User ID", "REPLACE_WITH_USER_ID"
    ws["A2"], ws["B2"] = "Password", "REPLACE_WITH_PASSWORD"
    ws.column_dimensions["A"].width = 15
    ws.column_dimensions["B"].width = 30
    wb.save(OUTPUT)
    print(f"Template created: {OUTPUT}")

if __name__ == "__main__":
    main()
