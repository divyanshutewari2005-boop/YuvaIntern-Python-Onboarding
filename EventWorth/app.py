
from flask import Flask, render_template, request, redirect, url_for

from database import (
    initialize_database,
    get_all_events,
    add_event
)

from recommender import recommend_events


app = Flask(__name__)

# Initialize database
initialize_database()


# ---------------- HOME PAGE ----------------

@app.route("/")
def home():
    return render_template("index.html")


# ---------------- RECOMMENDATION SYSTEM ----------------

@app.route("/recommend", methods=["POST"])
def recommend():

    user = {
        "profession": request.form.get("profession", "").strip(),
        "interests": request.form.get("interests", "").strip(),
        "skills": request.form.get("skills", "").strip(),
        "experience": request.form.get("experience", "Beginner"),
        "budget": request.form.get("budget", "0"),
        "mode": request.form.get("mode", "Both")
    }

    # Validate required fields
    if not user["profession"] or not user["interests"] or not user["skills"]:
        return "Please fill all required fields.", 400

    # Validate budget
    try:
        user["budget"] = float(user["budget"])

        if user["budget"] < 0:
            return "Budget cannot be negative.", 400

    except ValueError:
        return "Please enter a valid budget.", 400

    # Validate experience
    if user["experience"] not in [
        "Beginner", "Intermediate", "Advanced"
    ]:
        return "Invalid experience level.", 400

    # Validate mode
    if user["mode"] not in ["Online", "Offline", "Both"]:
        return "Invalid event mode.", 400

    # Get events from database
    events = get_all_events()

    # Generate recommendations
    recommendations = recommend_events(user, events)

    return render_template(
        "results.html",
        recommendations=recommendations,
        user=user
    )


# ---------------- ADMIN PANEL ----------------

@app.route("/admin")
def admin():

    return render_template("admin.html")


# ---------------- ADD NEW EVENT ----------------

@app.route("/add-event", methods=["POST"])
def add_new_event():

    data = {
        "title": request.form.get("title", "").strip(),
        "event_type": request.form.get("event_type", ""),
        "professions": request.form.get("professions", "").strip(),
        "interests": request.form.get("interests", "").strip(),
        "skills": request.form.get("skills", "").strip(),
        "experience_level": request.form.get("experience_level", ""),
        "mode": request.form.get("mode", ""),
        "cost": request.form.get("cost", ""),
        "description": request.form.get("description", "").strip()
    }

    # Check required fields
    required_fields = [
        data["title"],
        data["professions"],
        data["interests"],
        data["skills"],
        data["description"]
    ]

    if not all(required_fields):
        return "Please fill all required fields.", 400

    # Validate cost
    try:
        data["cost"] = float(data["cost"])

        if data["cost"] < 0:
            return "Cost cannot be negative.", 400

    except ValueError:
        return "Please enter a valid cost.", 400

    # Validate event type
    allowed_types = [
        "Workshop",
        "Hackathon",
        "Webinar",
        "Internship",
        "Conference",
        "Seminar",
        "Competition"
    ]

    if data["event_type"] not in allowed_types:
        return "Invalid event type.", 400

    # Validate experience level
    if data["experience_level"] not in [
        "Beginner", "Intermediate", "Advanced"
    ]:
        return "Invalid experience level.", 400

    # Validate event mode
    if data["mode"] not in ["Online", "Offline"]:
        return "Invalid event mode.", 400

    # Save event in database
    add_event(data)

    return redirect(url_for("admin", added="success"))


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":
    app.run(debug=True)
