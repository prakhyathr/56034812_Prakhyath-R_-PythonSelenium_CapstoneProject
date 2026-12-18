# Guru99 Bank UI Automation

Selenium + pytest framework (Page Object Model) for https://demo.guru99.com/V4/, built for the Skill Up SDET Track Bronze Badge capstone.

## Test cases
| ID | Description |
| --- | --- |
| TC-1 | Login page title matches expected |
| TC-2 | Login page shows UserID, Password, LOGIN and RESET |
| TC-3 | Login succeeds using credentials from Excel |
| TC-4 | Manager HomePage title matches expected |
| TC-5 | `Manager` and `New Customer` links are visible |

## Setup
```bash
python -m venv venv
venv\Scripts\activate          # Windows (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
python create_test_data.py     # then put your Guru99 User ID and Password in test_data/TestData.xlsx
```

## Run
```bash
pytest                    # browser from .env
pytest --browser chrome
pytest --browser edge
```

## Configuration
Settings (URL, browser, expected titles) are in `.env`. Credentials are in `test_data/TestData.xlsx` (`User ID` / `Password` in column A, values in column B).

## Screenshots
A screenshot is saved to `screenshots/` after every test as `<test_name>_<status>_<timestamp>.png`.

## Structure
```
conftest.py        browser setup + screenshot hook
pages/             page objects (base, login, manager home)
utils/             .env reader, Excel reader
tests/             TC-1 to TC-5
test_data/         TestData.xlsx
```
