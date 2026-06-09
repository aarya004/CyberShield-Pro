
import sqlite3

def create_database():

    conn = sqlite3.connect("cybershield.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS scans (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        target_ip TEXT,
        open_ports INTEGER,
        high_risk INTEGER,
        medium_risk INTEGER,
        low_risk INTEGER,
        scan_time TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_scan(
    target_ip,
    open_ports,
    high_risk,
    medium_risk,
    low_risk,
    scan_time
):

    conn = sqlite3.connect("cybershield.db")

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO scans (
        target_ip,
        open_ports,
        high_risk,
        medium_risk,
        low_risk,
        scan_time
    )
    VALUES (?, ?, ?, ?, ?, ?)
    """,
    (
        target_ip,
        open_ports,
        high_risk,
        medium_risk,
        low_risk,
        scan_time
    ))

    conn.commit()
    conn.close()


def get_all_scans():

    conn = sqlite3.connect("cybershield.db")

    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM scans
    ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


def get_statistics():

    conn = sqlite3.connect("cybershield.db")

    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM scans"
    )

    total_scans = cursor.fetchone()[0]

    cursor.execute(
        "SELECT SUM(open_ports) FROM scans"
    )

    total_ports = cursor.fetchone()[0]

    if total_ports is None:
        total_ports = 0

    cursor.execute(
        "SELECT SUM(high_risk) FROM scans"
    )

    total_high = cursor.fetchone()[0]

    if total_high is None:
        total_high = 0

    conn.close()

    return {
        "total_scans": total_scans,
        "total_ports": total_ports,
        "total_high": total_high
    }