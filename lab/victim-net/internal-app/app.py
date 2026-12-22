"""Internal 'ops' service — intentionally vulnerable (Chapter 5 pivot target).

Reachable only from the edge host (internal-net). The /ping endpoint concatenates the
`host` parameter straight into a shell command: a textbook OS command injection.
"""
import subprocess
from flask import Flask, request

app = Flask(__name__)


@app.get("/")
def index():
    return (
        "<h3>Internal Ops Dashboard</h3>"
        "<p>Connectivity check: <code>/ping?host=internal-db</code></p>"
    )


@app.get("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    # VULN: user input concatenated into a shell command -> command injection.
    result = subprocess.run(
        "ping -c 1 -W 1 " + host, shell=True, capture_output=True, text=True
    )
    return "<pre>" + result.stdout + result.stderr + "</pre>"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
