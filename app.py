from flask import Flask, render_template, request
from compiler_logic import compiler_simulator

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    output = None
    if request.method == "POST":
        code = request.form["code"]
        output = compiler_simulator(code)
    return render_template("index.html", output=output)

if __name__ == "__main__":
    app.run(debug=True)
