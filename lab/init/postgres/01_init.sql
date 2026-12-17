-- App DB is created by POSTGRES_DB=sportdata.
-- Airflow metadata DB:
SELECT 'CREATE DATABASE airflow'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'airflow')\gexec

\c sportdata

CREATE TABLE IF NOT EXISTS lab_smoke (
    id SERIAL PRIMARY KEY,
    note TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

INSERT INTO lab_smoke (note)
SELECT 'phoenix-lab ready'
WHERE NOT EXISTS (SELECT 1 FROM lab_smoke LIMIT 1);
