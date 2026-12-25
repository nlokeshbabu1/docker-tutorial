import os

import psycopg
from flask import Flask, jsonify, request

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


@app.post("/items")
def insert_item():

    data = request.get_json()

    if not data:
        return jsonify(error="JSON data required"), 400

    name = data.get("name")
    quantity = data.get("quantity")

    if not isinstance(name, str) or not name.strip():
        return jsonify(error="Valid name is required"), 400

    if type(quantity) is not int or quantity < 0:
        return jsonify(error="Valid quantity is required"), 400

    settings = {
        "host": os.environ.get("DB_HOST"),
        "dbname": os.environ.get("DB_NAME"),
        "user": os.environ.get("DB_USER"),
        "password": os.environ.get("DB_PASSWORD"),
        "port": os.environ.get("DB_PORT", "5432"),
        "connect_timeout": 5
    }

    try:
        with psycopg.connect(**settings) as connection:

            # Step 1: Create table if it does not exist
            connection.execute("""
                CREATE TABLE IF NOT EXISTS items (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    quantity INTEGER NOT NULL CHECK (quantity >= 0)
                )
            """)

            # Step 2: Insert item
            result = connection.execute(
                """
                INSERT INTO items (name, quantity)
                VALUES (%s, %s)
                RETURNING id, name, quantity
                """,
                (name.strip(), quantity)
            )

            item = result.fetchone()

        return jsonify({
            "message": "Item inserted successfully",
            "data": {
                "id": item[0],
                "name": item[1],
                "quantity": item[2]
            }
        }), 201

    except psycopg.Error:
        app.logger.exception("Database insert failed")
        return jsonify(error="Database insert failed"), 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
