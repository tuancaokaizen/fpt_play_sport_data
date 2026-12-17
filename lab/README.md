# Phoenix local lab

Isolated Docker stack for testing Sport data plumbing. **Does not touch `airflow-product`.**

## Services

| Service | Port | Notes |
|---|---|---|
| Postgres | 5432 | DB `sportdata` (+ `airflow` metadata) |
| Redis | 6379 | Standalone |
| Kafka | 9092 | KRaft single-node; advertised `kafka:9092` inside compose |
| Airflow UI | 8080 | `admin` / `admin` — Airflow **2.8.1** |

Variable / connection names mirror prod wiki (dummy values).

## Start

```bash
cd /home/tuanca/Documents/FTEL_Code/test/fpt_play_sport_data
cp -n .env.example .env
docker compose up -d
docker compose logs -f airflow-init
```

UI: http://localhost:8080 — unpause / trigger `lab_smoke_phoenix_stack`.

## Stop

```bash
docker compose down
# wipe volumes:
docker compose down -v
```
