
from flask import Flask, render_template, request
from scanner import scan_target
from risk_engine import get_risk, get_recommendation
from report_generator import generate_report

from database import (
    create_database,
    save_scan,
    get_all_scans,
    get_statistics
)

from datetime import datetime

app = Flask(__name__)

create_database()


@app.route("/")
def home():

    return render_template(
        "index.html"
    )


@app.route("/scan", methods=["POST"])
def scan():

    target = request.form["ip"]

    open_ports = scan_target(target)

    high_risk = 0
    medium_risk = 0
    low_risk = 0

    for item in open_ports:

        item["risk"] = get_risk(
            item["port"]
        )

        item["recommendation"] = (
            get_recommendation(
                item["port"]
            )
        )

        if item["risk"] == "HIGH":

            high_risk += 1

        elif item["risk"] == "MEDIUM":

            medium_risk += 1

        else:

            low_risk += 1

    current_time = datetime.now().strftime(
        "%d-%m-%Y %H:%M:%S"
    )

    with open(
        "scan_history.txt",
        "a"
    ) as file:

        file.write(
            f"[{current_time}] "
            f"Target: {target} | "
            f"Open Ports: {len(open_ports)} | "
            f"High Risk: {high_risk} | "
            f"Medium Risk: {medium_risk}\n"
        )

    generate_report(
        target,
        open_ports
    )

    save_scan(
        target,
        len(open_ports),
        high_risk,
        medium_risk,
        low_risk,
        current_time
    )

    return render_template(
        "result.html",
        target=target,
        open_ports=open_ports,
        total_ports=len(open_ports),
        high_risk=high_risk,
        medium_risk=medium_risk,
        low_risk=low_risk,
        scan_time=current_time
    )


@app.route("/history")
def history():

    scans = get_all_scans()

    return render_template(
        "history.html",
        scans=scans
    )


@app.route("/dashboard")
def dashboard():

    stats = get_statistics()

    return render_template(
        "dashboard.html",
        stats=stats
    )


if __name__ == "__main__":

    app.run(
        debug=True
    )
