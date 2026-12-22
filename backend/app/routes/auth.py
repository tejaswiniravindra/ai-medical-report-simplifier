import re
import secrets
import uuid
from typing import Optional, Dict, Any

from flask import Blueprint, request, jsonify
from sqlalchemy.exc import IntegrityError
from werkzeug.security import generate_password_hash, check_password_hash

from backend.app.config import Config
from backend.app.database.db import SessionLocal
from backend.app.models.entities import User, UserSession

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


def _serialize_user(u: User) -> Dict[str, Any]:
    return {
        "id": u.id,
        "full_name": u.full_name,
        "username": u.username,
        "email": u.email,
        "preferred_language": u.preferred_language,
        "created_at": u.created_at.isoformat() if u.created_at else None,
    }


def get_current_user_from_request() -> Optional[User]:
    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        return None
    token = auth_header[7:].strip()
    if not token:
        return None
    db = SessionLocal()
    try:
        sess = db.query(UserSession).filter(UserSession.token == token).first()
        if not sess:
            return None
        return db.query(User).filter(User.id == sess.user_id).first()
    finally:
        db.close()


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True) or {}
    full_name = (data.get("full_name") or "").strip()
    username = (data.get("username") or "").strip().lower()
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""
    preferred_language = data.get("preferred_language", "en")

    if len(full_name) < 2:
        return jsonify({"error": "Full name must be at least 2 characters."}), 400
    if not re.match(r"^[a-z0-9_.-]{3,32}$", username):
        return jsonify({"error": "Username must be 3-32 characters (letters, numbers, _, ., -)."}), 400
    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        return jsonify({"error": "Please enter a valid email address."}), 400
    if len(password) < 6:
        return jsonify({"error": "Password must be at least 6 characters."}), 400
    if "confirm_password" in data and password != (data.get("confirm_password") or ""):
        return jsonify({"error": "Passwords do not match."}), 400
    if preferred_language not in Config.SUPPORTED_LANGUAGES:
        preferred_language = "en"

    db = SessionLocal()
    try:
        if db.query(User).filter(User.username == username).first():
            return jsonify({"error": "That username is already taken."}), 409
        if db.query(User).filter(User.email == email).first():
            return jsonify({"error": "An account with this email already exists."}), 409

        user = User(
            id=uuid.uuid4().hex[:16],
            full_name=full_name,
            username=username,
            email=email,
            password_hash=generate_password_hash(password),
            preferred_language=preferred_language,
        )
        db.add(user)
        token = secrets.token_urlsafe(36)
        db.add(UserSession(token=token, user_id=user.id))
        db.commit()
        db.refresh(user)

        return jsonify({"token": token, "user": _serialize_user(user)}), 201
    except IntegrityError:
        db.rollback()
        return jsonify({"error": "An account with this username or email already exists."}), 409
    finally:
        db.close()


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    identifier = (data.get("identifier") or data.get("username") or data.get("email") or "").strip().lower()
    password = data.get("password") or ""

    if not identifier or not password:
        return jsonify({"error": "Username/email and password are required."}), 400

    db = SessionLocal()
    try:
        user = (
            db.query(User)
            .filter((User.username == identifier) | (User.email == identifier))
            .first()
        )
        if not user or not check_password_hash(user.password_hash, password):
            return jsonify({"error": "Invalid username/email or password."}), 401

        token = secrets.token_urlsafe(36)
        db.add(UserSession(token=token, user_id=user.id))
        db.commit()
        return jsonify({"token": token, "user": _serialize_user(user)})
    finally:
        db.close()


@auth_bp.route("/me", methods=["GET"])
def me():
    user = get_current_user_from_request()
    if not user:
        return jsonify({"error": "Not authenticated."}), 401
    return jsonify({"user": _serialize_user(user)})


@auth_bp.route("/profile", methods=["PUT"])
def update_profile():
    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        return jsonify({"error": "Authentication required."}), 401
    token = auth_header[7:].strip()

    data = request.get_json(silent=True) or {}
    db = SessionLocal()
    try:
        sess = db.query(UserSession).filter(UserSession.token == token).first()
        if not sess:
            return jsonify({"error": "Invalid or expired session."}), 401
        user = db.query(User).filter(User.id == sess.user_id).first()
        if not user:
            return jsonify({"error": "User not found."}), 404

        if "full_name" in data:
            fn = str(data["full_name"]).strip()
            if len(fn) < 2:
                return jsonify({"error": "Full name must be at least 2 characters."}), 400
            user.full_name = fn

        if "username" in data:
            un = str(data["username"]).strip().lower()
            if not re.match(r"^[a-z0-9_.-]{3,32}$", un):
                return jsonify({"error": "Username must be 3-32 valid characters."}), 400
            existing = db.query(User).filter((User.username == un) & (User.id != user.id)).first()
            if existing:
                return jsonify({"error": "Username is already taken."}), 409
            user.username = un

        if "preferred_language" in data and data["preferred_language"] in Config.SUPPORTED_LANGUAGES:
            user.preferred_language = data["preferred_language"]

        db.commit()
        db.refresh(user)
        return jsonify({"user": _serialize_user(user)})
    finally:
        db.close()


@auth_bp.route("/logout", methods=["POST"])
def logout():
    auth_header = request.headers.get("Authorization", "")
    if auth_header.startswith("Bearer "):
        token = auth_header[7:].strip()
        db = SessionLocal()
        try:
            db.query(UserSession).filter(UserSession.token == token).delete()
            db.commit()
        finally:
            db.close()
    return jsonify({"status": "logged_out"})

