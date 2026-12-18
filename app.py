"""Campus Event & Club Portal - a small Flask + SQLite web app."""
import re
import sqlite3

from flask import Flask, abort, redirect, render_template, request, url_for

from database import get_connection, init_db

app = Flask(__name__)
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def get_event(event_id):
    with get_connection() as conn:
        event = conn.execute("SELECT * FROM events WHERE id = ?", (event_id,)).fetchone()
        taken = conn.execute(
            "SELECT COUNT(*) FROM registrations WHERE event_id = ?", (event_id,)).fetchone()[0]
    if event is None:
        abort(404)
    return event, taken


@app.route("/")
def index():
    category = request.args.get("category", "").strip()
    query = request.args.get("q", "").strip()
    sql = "SELECT * FROM events WHERE 1=1"
    params = []
    if category:
        sql += " AND category = ?"
        params.append(category)
    if query:
        sql += " AND (title LIKE ? OR club LIKE ?)"
        params += [f"%{query}%", f"%{query}%"]
    sql += " ORDER BY event_date"
    with get_connection() as conn:
        events = conn.execute(sql, params).fetchall()
        categories = [r[0] for r in conn.execute(
            "SELECT DISTINCT category FROM events ORDER BY category")]
    return render_template("index.html", events=events, categories=categories,
                           selected=category, query=query)


@app.route("/event/<int:event_id>")
def event_detail(event_id):
    event, taken = get_event(event_id)
    return render_template("event.html", event=event, seats_left=event["capacity"] - taken)


@app.route("/event/<int:event_id>/register", methods=["GET", "POST"])
def register(event_id):
    event, taken = get_event(event_id)
    seats_left = event["capacity"] - taken
    errors, form = [], {}
    if request.method == "POST":
        form = {k: request.form.get(k, "").strip() for k in ("name", "reg_number", "email", "role")}
        if not form["name"]:
            errors.append("Please enter your full name.")
        if not form["reg_number"]:
            errors.append("Please enter your registration number.")
        if not EMAIL_RE.match(form["email"]):
            errors.append("Please enter a valid email address.")
        if form["role"] not in ("Attendee", "Volunteer"):
            errors.append("Please choose how you want to take part.")
        if seats_left <= 0:
            errors.append("Sorry, this event is full.")
        if not errors:
            try:
                with get_connection() as conn:
                    cur = conn.execute(
                        "INSERT INTO registrations (event_id, name, reg_number, email, role) "
                        "VALUES (?, ?, ?, ?, ?)",
                        (event_id, form["name"], form["reg_number"], form["email"].lower(), form["role"]))
                return redirect(url_for("confirmation", registration_id=cur.lastrowid))
            except sqlite3.IntegrityError:
                errors.append("This email is already registered for this event.")
    return render_template("register.html", event=event, seats_left=seats_left,
                           errors=errors, form=form)


@app.route("/confirmation/<int:registration_id>")
def confirmation(registration_id):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT r.*, e.title, e.club, e.event_date, e.venue FROM registrations r "
            "JOIN events e ON e.id = r.event_id WHERE r.id = ?", (registration_id,)).fetchone()
    if row is None:
        abort(404)
    return render_template("confirmation.html", reg=row)


@app.route("/my-registrations", methods=["GET", "POST"])
def my_registrations():
    email, rows = "", None
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT r.id, r.role, e.title, e.event_date, e.venue FROM registrations r "
                "JOIN events e ON e.id = r.event_id WHERE r.email = ? ORDER BY e.event_date",
                (email,)).fetchall()
    return render_template("my_registrations.html", rows=rows, email=email)


@app.errorhandler(404)
def not_found(_):
    return render_template("404.html"), 404


init_db()

if __name__ == "__main__":
    app.run(debug=True)
