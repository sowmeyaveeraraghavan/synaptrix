from database import get_connection, initialize_database

def seed_data():
    initialize_database()
    conn = get_connection()
    cursor = conn.cursor()

    # -------------------------------
    # INCIDENT 1: Privilege Escalation
    # -------------------------------
    cursor.execute("""
    INSERT OR REPLACE INTO incidents
    VALUES (?, ?, ?, ?, ?)
    """, (
        "privilege",
        "Privilege Escalation Incident",
        "Unauthorized access followed by privilege escalation.",
        "Gain administrative control over the system",
        92
    ))

    cursor.execute("DELETE FROM timeline WHERE incident_id = ?", ("privilege",))
    privilege_timeline_events = [
        "1:45 PM – Reconnaissance detected",
        "1:58 PM – Credential harvesting",
        "2:05 PM – Unauthorized remote access",
        "2:15 PM – Privilege escalation attempt"
    ]

    for event in privilege_timeline_events:
        cursor.execute(
            "INSERT INTO timeline (incident_id, event) VALUES (?, ?)",
            ("privilege", event)
        )

    cursor.execute("DELETE FROM responses WHERE incident_id = ?", ("privilege",))
    privilege_response_actions = [
        "Reset compromised credentials",
        "Isolate affected host",
        "Audit privileged account usage"
    ]

    for action in privilege_response_actions:
        cursor.execute(
            "INSERT INTO responses (incident_id, action) VALUES (?, ?)",
            ("privilege", action)
        )

    # ----------------------------------------
    # INCIDENT 2: Unauthorized Remote Access
    # ----------------------------------------
    cursor.execute("""
    INSERT OR REPLACE INTO incidents
    VALUES (?, ?, ?, ?, ?)
    """, (
        "remote",
        "Unauthorized Remote Access",
        "External attacker accessed the system through exposed credentials.",
        "Initial system access and reconnaissance",
        74
    ))

    cursor.execute("DELETE FROM timeline WHERE incident_id = ?", ("remote",))
    remote_timeline_events = [
        "11:30 AM – External IP connection detected",
        "11:36 AM – Multiple failed login attempts",
        "11:40 AM – Unauthorized login successful"
    ]

    for event in remote_timeline_events:
        cursor.execute(
            "INSERT INTO timeline (incident_id, event) VALUES (?, ?)",
            ("remote", event)
        )

    cursor.execute("DELETE FROM responses WHERE incident_id = ?", ("remote",))
    remote_response_actions = [
        "Block malicious IP address",
        "Force password reset",
        "Enable multi-factor authentication"
    ]

    for action in remote_response_actions:
        cursor.execute(
            "INSERT INTO responses (incident_id, action) VALUES (?, ?)",
            ("remote", action)
        )

    conn.commit()
    conn.close()

if __name__ == "__main__":
    seed_data()
