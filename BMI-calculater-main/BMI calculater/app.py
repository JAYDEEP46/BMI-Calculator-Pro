
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def index():
    bmi = None
    if request.method == "POST":
        w = float(request.form["weight"])
        h = float(request.form["height"]) / 100
        bmi = round(w/(h*h),2)
    return render_template("index.html", bmi=bmi)

if __name__ == "__main__":
    app.run(debug=True)
