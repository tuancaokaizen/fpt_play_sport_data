"""Lab-only smoke DAG. Does not import airflow-product / phoenix code."""

from __future__ import annotations

import json
from datetime import datetime

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.models import Variable


def _check_postgres():
    from airflow.providers.postgres.hooks.postgres import PostgresHook

    hook = PostgresHook(postgres_conn_id="postgres__phoenix_154_11__4product")
    rows = hook.get_records("SELECT id, note FROM lab_smoke ORDER BY id LIMIT 5")
    print("postgres ok:", rows)


def _check_redis():
    import redis

    raw = Variable.get("common__redis_nodes_111_86_87__4product")
    nodes = json.loads(raw) if isinstance(raw, str) else raw
    node = nodes[0]
    r = redis.Redis(host=node["host"], port=int(node["port"]), decode_responses=True)
    r.set("phoenix-lab:smoke", "ok", ex=60)
    assert r.get("phoenix-lab:smoke") == "ok"
    print("redis ok")


def _check_kafka():
    # Prefer confluent if present; else kafka-python-ish skip with clear message
    brokers = Variable.get("fpl__kafka_server__sport_data_147__4product")
    try:
        from confluent_kafka import Producer

        p = Producer({"bootstrap.servers": brokers})
        p.produce("phoenix.lab.smoke", value=b"ok")
        p.flush(5)
        print("kafka produce ok:", brokers)
    except Exception as exc:  # noqa: BLE001 — lab smoke
        print("kafka check skipped/failed:", type(exc).__name__, exc)
        raise


def _check_vars():
    for key in (
        "phoenix__token_sportmonks__4product",
        "phoenix__conf_sportdata__4product",
        "fpl__kafka_server__sport_data_147__4product",
        "common__redis_nodes_111_86_87__4product",
    ):
        val = Variable.get(key)
        print("var", key, "present", bool(val))


with DAG(
    dag_id="lab_smoke_phoenix_stack",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["lab", "phoenix-smoke"],
) as dag:
    PythonOperator(task_id="check_vars", python_callable=_check_vars)
    PythonOperator(task_id="check_postgres", python_callable=_check_postgres)
    PythonOperator(task_id="check_redis", python_callable=_check_redis)
    PythonOperator(task_id="check_kafka", python_callable=_check_kafka)
