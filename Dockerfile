FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY cleaning.py load_to_db.py star_schema.sql ./
CMD ["python", "load_to_db.py"]