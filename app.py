from flask import Flask, render_template, request
import re

app = Flask(__name__)

def check_password(password):
    score = 0

    if len(password) >= 8:
        score += 2

    if re.search(r"[A-Z]", password):
        score += 2

    if re.search(r"[a-z]", password):
        score += 2

    if re.search(r"\d", password):
        score += 2

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 2

    if score >= 8:
        strength = "Strong"
    elif score >= 5:
        strength = "Medium"
    else:
        strength = "Weak"

    return score, strength


@app.route("/", methods=["GET", "POST"])
def home():
    score = None
    strength = None

    if request.method == "POST":
        password = request.form["password"]
        score, strength = check_password(password)

    return render_template(
        "index.html",
        score=score,
        strength=strength
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)