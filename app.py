import os
from functools import wraps
from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
from database import init_db, get_connection, get_all_faqs, add_faq, update_faq, delete_faq
from nlp import get_answer

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-before-deploy")
ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "change-me-now")

with app.app_context():
    init_db()

def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("admin_logged_in"):
            return redirect(url_for("admin_login"))
        return view(*args, **kwargs)
    return wrapped

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    question = (data.get("message") or "").strip()
    if not question:
        return jsonify({"answer": "Please type a question."}), 400
    answer = get_answer(question, get_all_faqs())
    return jsonify({"answer": answer})

@app.route("/admin", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session["admin_logged_in"] = True
            return redirect(url_for("admin_dashboard"))
        flash("Invalid username or password.")
    return render_template("login.html")

@app.route("/admin/dashboard")
@login_required
def admin_dashboard():
    return render_template("admin.html", faqs=get_all_faqs())

@app.route("/admin/add", methods=["POST"])
@login_required
def admin_add():
    question = request.form.get("question", "").strip()
    answer = request.form.get("answer", "").strip()
    if question and answer:
        add_faq(question, answer)
        flash("College information added.")
    else:
        flash("Both question and answer are required.")
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/update/<int:faq_id>", methods=["POST"])
@login_required
def admin_update(faq_id):
    question = request.form.get("question", "").strip()
    answer = request.form.get("answer", "").strip()
    if question and answer:
        update_faq(faq_id, question, answer)
        flash("College information updated.")
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/delete/<int:faq_id>", methods=["POST"])
@login_required
def admin_delete(faq_id):
    delete_faq(faq_id)
    flash("College information deleted.")
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/logout")
def admin_logout():
    session.clear()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
