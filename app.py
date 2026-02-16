from flask import Flask, render_template, request

app = Flask(__name__)


# Agent Brain (Decision Logic)
def generate_plan(subjects, days, max_hours):

    if max_hours <= 0 or days <= 0:
        return {}

    schedule = {
        f"Day {i+1}": {
            "tasks": [],
            "used_hours": 0
        }
        for i in range(days)
    }

    # remaining hours
    for s in subjects:
        s["hours_left"] = s["chapters"] * s["difficulty"]

    day_index = 0

    # continue until all done
    while any(s["hours_left"] > 0 for s in subjects):

        for subject in subjects:

            if subject["hours_left"] <= 0:
                continue

            placed = False
            attempts = 0

            # try to find a day with free capacity
            while attempts < days:

                day = schedule[f"Day {day_index+1}"]

                # STRICT CHECK (no overflow allowed)
                if day["used_hours"] + 1 <= max_hours:

                    day["tasks"].append(f'{subject["name"]} (1 hr)')
                    day["used_hours"] += 1
                    subject["hours_left"] -= 1
                    placed = True
                    break

                day_index = (day_index + 1) % days
                attempts += 1

            # if no day has space → stop safely
            if not placed:
                return schedule

    return schedule


# Routes
@app.route("/", methods=["GET", "POST"])
def index():

    schedule = None

    if request.method == "POST":

        days = int(request.form["days"])
        max_hours = int(request.form["max_hours"])

        names = request.form.getlist("name")
        chapters = request.form.getlist("chapters")
        difficulty = request.form.getlist("difficulty")

        subjects = []

        for i in range(len(names)):
            subjects.append({
                "name": names[i],
                "chapters": int(chapters[i]),
                "difficulty": int(difficulty[i])
            })

        schedule = generate_plan(subjects, days, max_hours)

    return render_template("index.html", schedule=schedule)


if __name__ == "__main__":
    app.run(debug=True)
