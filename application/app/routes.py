from flask import Blueprint, current_app, jsonify, render_template_string, request

bp = Blueprint("main", __name__)

_ADMIN_TEMPLATE = """<!DOCTYPE html>
<html>
<head><title>Admin</title></head>
<body>
  <h1>Edit Homepage Message</h1>
  {% if error %}<p style="color:red">{{ error }}</p>{% endif %}
  {% if success %}<p style="color:green">Message updated.</p>{% endif %}
  <form method="post">
    <label>Message:<br>
      <textarea name="message" rows="4" cols="60">{{ message }}</textarea>
    </label><br><br>
    <label>Password:<br>
      <input type="password" name="password">
    </label><br><br>
    <button type="submit">Update</button>
  </form>
</body>
</html>"""


@bp.route("/")
def index():
    return current_app.message_service.get_message()


@bp.route("/health")
def health():
    return jsonify({"status": "ok"})


@bp.route("/admin", methods=["GET", "POST"])
def admin():
    svc = current_app.message_service
    error = None
    success = False
    if request.method == "POST":
        configured = current_app.config["ADMIN_PASSWORD"]
        if not configured or request.form.get("password", "") != configured:
            error = "Invalid password"
        else:
            svc.set_message(request.form.get("message", ""))
            success = True
    return render_template_string(
        _ADMIN_TEMPLATE,
        message=svc.get_message(),
        error=error,
        success=success,
    )
