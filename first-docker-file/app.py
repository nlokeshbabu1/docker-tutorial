import os

import psycopg
from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(message="Hello from Flask running in Docker!", health="/health", database="/db")


@app.get("/health")
def health():
    return jsonify(status="healthy")


@app.get("/db")
def database_status():
    settings = {
        "host": os.environ.get("DB_HOST"),
        "dbname": os.environ.get("DB_NAME"),
        "user": os.environ.get("DB_USER"),
        "password": os.environ.get("DB_PASSWORD"),
    }
    if not all(settings.values()):
        return jsonify(database="unavailable", error="Set DB_HOST, DB_NAME, DB_USER, and DB_PASSWORD."), 503

    settings["port"] = os.environ.get("DB_PORT", "5432")
    settings["connect_timeout"] = 5
    try:
        with psycopg.connect(**settings) as connection:
            version = connection.execute("SELECT version()").fetchone()[0]
        return jsonify(database="connected", version=version)
    except psycopg.Error:
        app.logger.exception("Could not connect to PostgreSQL")
        return jsonify(database="unavailable", error="Could not connect to PostgreSQL."), 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
