from flask import Flask, jsonify, render_template
from database import get_connection, initialize_database

# Explicitly tell Flask where templates & static files are
app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)

# Initialize database on startup
initialize_database()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/incident/<incident_id>")
def get_incident(incident_id):
    conn = get_connection()
    cursor = conn.cursor()

    incident = cursor.execute(
        "SELECT * FROM incidents WHERE id = ?",
        (incident_id,)
    ).fetchone()

    if not incident:
        conn.close()
        return jsonify({"error": "Incident not found"}), 404

    timeline = cursor.execute(
        "SELECT event FROM timeline WHERE incident_id = ?",
        (incident_id,)
    ).fetchall()

    responses = cursor.execute(
        "SELECT action FROM responses WHERE incident_id = ?",
        (incident_id,)
    ).fetchall()

    conn.close()

    return jsonify({
        "id": incident["id"],
        "title": incident["title"],
        "summary": incident["summary"],
        "intent": incident["intent"],
        "confidence": incident["confidence"],
        "timeline": [t["event"] for t in timeline],
        "response": [r["action"] for r in responses]
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

