# Run from D:\ARTISAN_AI in PowerShell. Does not delete anything.
py -3.12 -m venv .venv
.\.venv\Scripts\python -m pip install --upgrade pip
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m database.db
.\.venv\Scripts\python -m pytest -q
.\.venv\Scripts\python -m application.main
