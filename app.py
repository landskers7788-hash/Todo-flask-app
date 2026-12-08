import json
import os
from flask import Flask, request, redirect, url_for, render_template

app = Flask(__name__)
DATA_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2, ensure_ascii=False)


@app.route("/", methods=["GET", "POST"])
def home():
    mga_gawain = load_tasks()

    if request.method == "POST":
        bagong_gawain = request.form.get("gawain", "").strip()
        if bagong_gawain:
            mga_gawain.append({"text": bagong_gawain, "done": False})
            save_tasks(mga_gawain)
        return redirect(url_for("home"))

    return render_template("index.html", mga_gawain=mga_gawain)


@app.route("/toggle/<int:index>")
def toggle(index):
    mga_gawain = load_tasks()
    if 0 <= index < len(mga_gawain):
        mga_gawain[index]["done"] = not mga_gawain[index]["done"]
        save_tasks(mga_gawain)
    return redirect(url_for("home"))


@app.route("/delete/<int:index>")
def delete(index):
    mga_gawain = load_tasks()
    if 0 <= index < len(mga_gawain):
        mga_gawain.pop(index)
        save_tasks(mga_gawain)
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)