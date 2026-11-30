from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    # Place index.html inside a 'templates/' folder
    return render_template("index.html")

@app.route("/api/students")
def get_students():
    return jsonify([
        {"regNo": "BSDS-2024-001", "name": "Ali Ahmed", "cgpa": "3.65"}
    ])

if __name__ == "__main__":
    app.run(debug=True)