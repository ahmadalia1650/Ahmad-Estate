# Ahmad Estate — Flask Server Entry Point
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

# Ensure the project root is on sys.path so `python_server.*` imports resolve
# when this file is run directly: `python python_server/server.py`
PROJECT_ROOT = Path(__file__).parent.parent.resolve()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from dotenv import load_dotenv
load_dotenv(dotenv_path=PROJECT_ROOT / ".env")

from flask import Flask, jsonify, send_from_directory, request
from flask_cors import CORS

from python_server.database import init_db
from python_server.routes.properties import properties_bp
from python_server.routes.inquiries  import inquiries_bp
from python_server.routes.newsletter import newsletter_bp
from python_server.routes.favorites  import favorites_bp
from python_server.routes.agents     import agents_bp

# ── Bootstrap ────────────────────────────────────────────────────────────────

PORT     = int(os.getenv("PORT", 3000))
ENV      = os.getenv("NODE_ENV", os.getenv("FLASK_ENV", "development"))
IS_DEV   = ENV != "production"

# Initialise DB (creates / migrates schema and seeds data)
init_db()

# ── App factory ──────────────────────────────────────────────────────────────

app = Flask(
    __name__,
    static_folder=str(PROJECT_ROOT / "public"),
    static_url_path="",
)
CORS(app)

# ── Request logger (dev only) ────────────────────────────────────────────────

if IS_DEV:
    @app.before_request
    def _log_request():
        ts = datetime.now(timezone.utc).isoformat()
        print(f"[{ts}] {request.method} {request.path}")

# ── API Blueprints ───────────────────────────────────────────────────────────

app.register_blueprint(properties_bp, url_prefix="/api/properties")
app.register_blueprint(inquiries_bp,  url_prefix="/api/inquiries")
app.register_blueprint(newsletter_bp, url_prefix="/api/newsletter")
app.register_blueprint(favorites_bp,  url_prefix="/api/favorites")
app.register_blueprint(agents_bp,     url_prefix="/api/agents")

# ── Health check ─────────────────────────────────────────────────────────────

@app.get("/api/health")
def health():
    return jsonify({
        "success":   True,
        "service":   "Ahmad Estate API",
        "version":   "1.0.0",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    })

# ── 404 for unknown /api/* routes ────────────────────────────────────────────

@app.errorhandler(404)
def not_found(err):
    if request.path.startswith("/api/"):
        return jsonify({"success": False, "error": f"API route not found: {request.path}"}), 404
    # SPA fallback — serve index.html for all non-API GET requests
    return send_from_directory(str(PROJECT_ROOT / "public"), "index.html")

# ── Global error handler ─────────────────────────────────────────────────────

@app.errorhandler(Exception)
def handle_exception(err):
    status  = getattr(err, "code", 500)
    message = getattr(err, "description", str(err)) or "Internal Server Error"
    print(f"[ERROR] {request.method} {request.path} — {status}: {message}")
    payload = {"success": False, "error": message}
    if IS_DEV:
        import traceback
        payload["stack"] = traceback.format_exc()
    return jsonify(payload), status

# ── Static frontend ──────────────────────────────────────────────────────────

@app.get("/")
def serve_index():
    return send_from_directory(str(PROJECT_ROOT / "public"), "index.html")


@app.get("/admin")
def serve_admin():
    return send_from_directory(str(PROJECT_ROOT / "public"), "admin.html")

# ── Entry point ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("")
    print("╔══════════════════════════════════════════════════╗")
    print("║         Ahmad Estate — Server Running            ║")
    print("╠══════════════════════════════════════════════════╣")
    print(f"║  Local:   http://localhost:{PORT}                  ║")
    print(f"║  Mode:    {ENV:<39}║")
    print("╚══════════════════════════════════════════════════╝")
    print("")
    app.run(host="0.0.0.0", port=PORT, debug=IS_DEV)
