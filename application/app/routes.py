from flask import Blueprint, jsonify

bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    return "Hello world!"


@bp.route("/health")
def health():
    return jsonify({"status": "ok"})
