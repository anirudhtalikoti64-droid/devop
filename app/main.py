import json, re, subprocess
from flask import Flask, request, jsonify, render_template
from prometheus_flask_exporter import PrometheusMetrics
from prometheus_client import Gauge

app = Flask(__name__)
metrics = PrometheusMetrics(app)          # exposes /metrics
VULNS = Gauge("image_vulnerabilities", "Vulns by severity", ["image", "severity"])
IMAGE_RE = re.compile(r"^[a-z0-9][a-z0-9._/:@-]{0,200}$")   # blocks option/command injection
HISTORY = []                              # swap for SQLite/Postgres later

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/")
def index():
    return render_template("index.html", history=HISTORY)

@app.post("/scan")
def scan():
    image = (request.get_json(silent=True) or {}).get("image", "")
    if not IMAGE_RE.match(image):
        return jsonify(error="invalid image name"), 400
    proc = subprocess.run(                # list args, no shell=True
        ["trivy", "image", "--quiet", "--format", "json", image],
        capture_output=True, text=True, timeout=300)
    if proc.returncode != 0:
        return jsonify(error="scan failed"), 502
    counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
    for res in json.loads(proc.stdout).get("Results", []):
        for v in res.get("Vulnerabilities") or []:
            counts[v["Severity"]] = counts.get(v["Severity"], 0) + 1
    for sev, n in counts.items():
        VULNS.labels(image, sev).set(n)   # feeds Grafana
    HISTORY.append({"image": image, **counts})
    return jsonify(image=image, counts=counts)