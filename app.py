
from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

with open("student_model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        attendance = int(request.form["attendance"])
        score = int(request.form["score"])
        prediction = model.predict([[attendance, score]])[0]
        result = "PASS" if prediction == 1 else "FAIL"
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
