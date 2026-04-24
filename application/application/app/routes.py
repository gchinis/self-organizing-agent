import os
from flask import Blueprint, render_template, redirect, url_for, flash, current_app
from flask_login import login_user, logout_user, login_required
from .auth import AdminUser
from .forms import LoginForm, MessageForm

main = Blueprint("main", __name__)


def _read_message():
    path = current_app.config["MESSAGE_FILE"]
    if path and os.path.exists(path):
        text = open(path).read().strip()
        return text if text else "Hello, World!"
    return "Hello, World!"


def _write_message(text):
    path = current_app.config["MESSAGE_FILE"]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)


@main.route("/")
def index():
    return render_template("index.html", message=_read_message())


@main.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        if (
            form.username.data == current_app.config["ADMIN_USERNAME"]
            and form.password.data == current_app.config["ADMIN_PASSWORD"]
        ):
            login_user(AdminUser())
            return redirect(url_for("main.admin"))
        flash("Invalid credentials")
    return render_template("login.html", form=form)


@main.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("main.index"))


@main.route("/admin", methods=["GET", "POST"])
@login_required
def admin():
    form = MessageForm()
    if form.validate_on_submit():
        _write_message(form.message.data)
        flash("Message updated")
        return redirect(url_for("main.admin"))
    form.message.data = _read_message()
    return render_template("admin.html", form=form)
