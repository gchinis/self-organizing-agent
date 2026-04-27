import os

from flask import Flask


def create_app(config=None):
    app = Flask(__name__)

    app.config["DATABASE"] = os.path.join(app.root_path, "..", "data", "messages.db")
    app.config["ADMIN_PASSWORD"] = os.environ.get("ADMIN_PASSWORD", "admin")

    if config:
        app.config.update(config)

    from .routes import bp
    app.register_blueprint(bp)

    return app
