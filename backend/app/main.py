from flask import Flask, jsonify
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

    CORS(
        app,
        resources={r"/api/*": {"origins": Config.ALLOWED_ORIGINS}},
        supports_credentials=False,
    )

    app.register_blueprint(api_bp)
    app.register_blueprint(auth_bp)

    @app.errorhandler(413)
    def too_large(_e):
        return jsonify({"error": f"File exceeds the {Config.MAX_UPLOAD_MB} MB upload limit."}), 413

    @app.errorhandler(500)
    def internal_error(_e):
        return jsonify({"error": "Unexpected server error while processing your request. Please retry."}), 500

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False, threaded=True)

