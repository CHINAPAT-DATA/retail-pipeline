from airflow.providers.standard.operators.python import PythonOperator
from airflow.sdk import DAG

from load_to_db import build_star_schema, check_rows, load_sales

with DAG(dag_id="retail_pipeline", schedule=None, catchup=False) as dag:
    load = PythonOperator(task_id="load_sales", python_callable=load_sales)
    build = PythonOperator(task_id="build_star_schema", python_callable=build_star_schema)
    check = PythonOperator(task_id="check_rows", python_callable=check_rows)

    load >> build >> check