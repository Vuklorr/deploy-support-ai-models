from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    'owner': 'airflow',
    'start_date': datetime(2025, 10, 13),
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
}

with DAG(
    '2lab_dag',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False
) as dag:

    task_hello = BashOperator(
        task_id='print_hello',
        bash_command='echo "Hello World"'
    )

    task_goodbye = BashOperator(
        task_id='print_goodbye',
        bash_command='echo "Goodbye"'
    )

    task_hello >> task_goodbye
