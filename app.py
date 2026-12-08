import os
import sqlite3
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "ths_360.db")


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def asegurar_bd():
    conn = get_db_connection()
    tabla = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='politicas'"
    ).fetchone()
    conn.close()

    if not tabla:
        import init_db  # Ejecuta tu script init_db.py si aún no existe la tabla


asegurar_bd()


@app.route("/")
def index():
    conn = get_db_connection()
    politicas = conn.execute("SELECT * FROM politicas ORDER BY id ASC").fetchall()
    ocupaciones = conn.execute("SELECT * FROM ocupaciones ORDER BY codigo_cuoc ASC").fetchall()
    validaciones = conn.execute("SELECT * FROM validaciones ORDER BY id DESC LIMIT 10").fetchall()
    conn.close()
    return render_template(
        "index.html",
        politicas=politicas,
        ocupaciones=ocupaciones,
        validaciones=validaciones
    )


@app.route("/api/validar", methods=["POST"])
def validar_candidato():
    data = request.get_json() or {}
    documento = str(data.get("documento", "")).strip()
    cargo = str(data.get("cargo", "")).strip()
    modalidad = str(data.get("modalidad", "")).strip()
    rethus_ok = 1 if data.get("rethus_ok") else 0

    if not documento or not cargo:
        return jsonify({"error": "Documento y cargo son obligatorios."}), 400

    if not rethus_ok:
        estado = "BLOQUEADO - Sin validación ReTHUS"
    elif modalidad == "OPS / CTA (Misional)":
        estado = "ALERTA - Revisar formalización (Ley 1438 / Res. 1444)"
    else:
        estado = "APTO PARA CONTINUAR"

    conn = get_db_connection()
    conn.execute(
        "INSERT INTO validaciones (documento, cargo, modalidad, rethus_ok, estado) VALUES (?, ?, ?, ?, ?)",
        (documento, cargo, modalidad, rethus_ok, estado)
    )
    conn.commit()
    conn.close()

    return jsonify({"estado": estado, "documento": documento, "cargo": cargo})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)