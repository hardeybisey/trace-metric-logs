from datetime import datetime
from airflow import DAG
from airflow.providers.standard.operators.empty import EmptyOperator
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator


# https://openlineage.io/docs/integrations/airflow/usage
# https://openlineage.io/docs/integrations/about

with DAG(
    dag_id="simple_postgres_dag",
    start_date=datetime(2025, 1, 1),
    schedule="@once",
    catchup=False,
    default_args={},
) as dag:
    start = EmptyOperator(task_id="start")
    end = EmptyOperator(task_id="end")

    create_table = SQLExecuteQueryOperator(
        task_id="create_pet_table",
        conn_id="postgres_default",
        sql="""
        CREATE TABLE IF NOT EXISTS pet (
            pet_id SERIAL PRIMARY KEY,
            name VARCHAR NOT NULL,
            pet_type VARCHAR NOT NULL,
            birth_date DATE NOT NULL,
            owner VARCHAR NOT NULL
        );
        """,
    )

    insert_data = SQLExecuteQueryOperator(
        task_id="populate_pet_table",
        conn_id="postgres_default",
        sql="""
        INSERT INTO pet (name, pet_type, birth_date, owner)
        VALUES ('Max', 'Dog', '2018-07-05', 'Jane');
    """,
    )

    start >> create_table >> insert_data >> end
