import os
import re
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from backend.app.config import Config
from backend.app.database.db import init_db
from backend.app.routes.api import api_bp
from backend.app.routes.auth import auth_bp
from backend.app.utils.sample_generator import generate_all_sample_reports


def create_app() -> Flask:
    Config.ensure_dirs()
    init_db()
    generate_all_sample_reports(force=False)

    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = Config.MAX_CONTENT_LENGTH

    cors_origins: list = list(Config.ALLOWED_ORIGINS)
    if Config.ALLOW_VERCEL_PREVIEWS:
        cors_origins.append(re.compile(r"^https://[a-zA-Z0-9-]+\.vercel\.app$"))

    CORS(
        app,
        resources={
            r"/api/*": {
                "origins": cors_origins,
                "methods": ["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
                "allow_headers": ["Content-Type", "Authorization"],
                "expose_headers": ["Content-Disposition", "Content-Range", "Accept-Ranges"],
            }
        },
        supports_credentials=False,
    )

    app.register_blueprint(api_bp)
    app.register_blueprint(auth_bp)

    @app.errorhandler(404)
    def not_found(e):
        if request.path.startswith("/api/"):
            return jsonify({"error": f"API endpoint not found: {request.path}"}), 404
        return e

    @app.errorhandler(405)
    def method_not_allowed(e):
        if request.path.startswith("/api/"):
            return jsonify({"error": f"HTTP method {request.method} is not allowed on {request.path}."}), 405
        return e

    @app.errorhandler(413)
    def too_large(_e):
        return jsonify({"error": f"File exceeds the {Config.MAX_UPLOAD_MB} MB upload limit."}), 413

    @app.errorhandler(500)
    def internal_error(_e):
        return jsonify({"error": "Unexpected server error while processing your request. Please retry."}), 500

    # When deployed as a unified container (SERVE_FRONTEND_DIST=true), serve the React SPA
    dist_dir = Config.FRONTEND_DIST_DIR
    serve_dist = os.getenv("SERVE_FRONTEND_DIST", "false").lower() == "true"
    if serve_dist and dist_dir.exists() and (dist_dir / "index.html").exists():

        @app.route("/", defaults={"path": ""})
        @app.route("/<path:path>")
        def serve_spa(path: str):
            if path.startswith("api/"):
                return jsonify({"error": "API route not found."}), 404
            candidate = (dist_dir / path).resolve()
            if path and str(candidate).startswith(str(dist_dir.resolve())) and candidate.is_file():
                return send_from_directory(dist_dir, path)
            return send_from_directory(dist_dir, "index.html")

    return app


app = create_app()

if __name__ == "__main__":
    host = os.getenv("FLASK_HOST", "0.0.0.0" if os.getenv("PORT") else "127.0.0.1")
    port = int(os.getenv("PORT", os.getenv("FLASK_PORT", "5000")))
    app.run(host=host, port=port, debug=False, threaded=True)

