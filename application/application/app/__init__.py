import os
from flask import Flask
from flask_login import LoginManager
from config import config
from .auth import AdminUser

login_manager = LoginManager()


def create_app(config_name=None):
    if config_name is None:
        config_name = os.environ.get("FLASK_ENV", "default")
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    login_manager.init_app(app)
    login_manager.login_view = "main.login"

    @login_manager.user_loader
    def load_user(user_id):
        if user_id == "admin":
            return AdminUser()
        return None

    from .routes import main

    app.register_blueprint(main)

    return app
