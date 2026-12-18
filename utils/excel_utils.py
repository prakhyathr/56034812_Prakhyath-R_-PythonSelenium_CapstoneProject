import os
from openpyxl import load_workbook
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEST_DATA_PATH = os.path.join(PROJECT_ROOT, "test_data", "TestData.xlsx")
class ExcelUtils:

    @staticmethod
    def read_credentials(file_path: str = TEST_DATA_PATH) -> dict:
        """
        Read login credentials from the sheet.

        layout (column A = label, column B = value):
            A1: User ID    B1: <your user id>
            A2: Password   B2: <your password>

        Returns: {"User ID": "...", "Password": "..."}
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(
                f"{file_path} not found. Run 'python create_test_data.py' first."
            )
        workbook = load_workbook(file_path, data_only=True)
        sheet = workbook.active

        data = {}
        for row in sheet.iter_rows(min_row=1, max_col=2, values_only=True):
            label, value = row
            if label is not None:
                data[str(label).strip()] = "" if value is None else str(value).strip()
        workbook.close()

        for required in ("User ID", "Password"):
            if required not in data:
                raise ValueError(f"'{required}' row label missing in {file_path}")
        return {"User ID": data["User ID"], "Password": data["Password"]}
