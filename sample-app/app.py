"""
Sample app for the 90 Days of DevOps & DevSecOps course.

!!! INTENTIONALLY INSECURE !!!
Used for scanning and hardening practice only. Never deploy it to the public
internet. The list of planted issues is in SPOILERS.md; try to find them with
tools first.
"""
import os
import sqlite3

from flask import Flask, jsonify, request

app = Flask(__name__)
app.config["SECRET_KEY"] = "super-secret-key-123"  # noqa: S105

DB_PATH = os.environ.get("DB_PATH", "/tmp/app.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("CREATE TABLE IF NOT EXISTS items (id INTEGER PRIMARY KEY, name TEXT)")
    return conn


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/items")
def list_items():
    conn = get_db()
    rows = conn.execute("SELECT id, name FROM items").fetchall()
    return jsonify([{"id": r[0], "name": r[1]} for r in rows])


@app.post("/items")
def add_item():
    name = (request.get_json(silent=True) or {}).get("name", "")
    conn = get_db()
    conn.execute("INSERT INTO items (name) VALUES (?)", (name,))
    conn.commit()
    return jsonify(created=name), 201


@app.get("/search")
def search():
    q = request.args.get("q", "")
    conn = get_db()
    rows = conn.execute(f"SELECT id, name FROM items WHERE name LIKE '%{q}%'").fetchall()
    return jsonify([{"id": r[0], "name": r[1]} for r in rows])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)  # noqa: S104,S201
