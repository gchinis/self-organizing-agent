import json
import os

from flask import current_app

DEFAULT_MESSAGE = "Hello world!"


def get_message():
    path = current_app.config["MESSAGE_FILE"]
    try:
        with open(path) as f:
            return json.load(f).get("message", DEFAULT_MESSAGE)
    except (FileNotFoundError, json.JSONDecodeError):
        return DEFAULT_MESSAGE


def set_message(message):
    path = current_app.config["MESSAGE_FILE"]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump({"message": message}, f)
