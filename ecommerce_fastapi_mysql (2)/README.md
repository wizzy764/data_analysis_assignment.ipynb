# E-commerce Sample (FastAPI + MySQL)

This project includes:

- `ecommerce_schema.sql` — SQL file to create the MySQL database and schema.
- A simple FastAPI CRUD backend that demonstrates operations for **Customers** and **Products**.
- Files: `main.py`, `models.py`, `database.py`, `crud.py`, `schemas.py`.
- `requirements.txt` for Python dependencies.

## Quick setup (local)

1. Install Python 3.10+ and MySQL server.
2. Create a Python virtual environment and install requirements:
```bash
python -m venv venv
source venv/bin/activate   # on Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3. Create the database using the SQL file. From MySQL CLI or workbench:
```sql
-- in mysql client
SOURCE /path/to/ecommerce_schema.sql;
```

Alternatively run `mysql -u root -p < ecommerce_schema.sql` from terminal.

4. Set environment variables (create a `.env` file):
```
DB_USER=root
DB_PASSWORD=yourpassword
DB_HOST=127.0.0.1
DB_PORT=3306
DB_NAME=ecommerce_db
```

5. Run the FastAPI app:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

6. Open docs: http://127.0.0.1:8000/docs

## Notes and extensions
- This is a minimal starting point. For production: add password hashing, authentication, input validation, migrations (Alembic), pagination, tests, and CI.
- The SQL file includes constraints (PRIMARY KEY, FOREIGN KEY, UNIQUE, CHECK) and indexes.
- CRUD endpoints implemented for Customers and Products. You can extend to Orders and OrderItems similarly.

