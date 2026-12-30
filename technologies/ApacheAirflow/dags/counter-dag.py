from typing import Any

from airflow.sdk import dag, task
import pendulum

@dag(
    dag_id="counter_dag", 
    schedule="@hourly",
    start_date=pendulum.datetime(2026, 12, 1, tz="UTC"),
    catchup=False,
)
def counter_dag():
    @task
    def fetch_count(date: str) -> dict:
        count = 1
        return {"date": date, "count": count}

    fetch_result = fetch_count(date="{{ ds }}")

    @task
    def format_report(payload: Any) -> None:
        print(payload)

    format_report(fetch_result)

counter_dag()