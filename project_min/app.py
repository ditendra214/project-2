from flask import Flask
from flask import request
from flask import jsonify
from flask import render_template
app = Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html",name = "Flask")
@app.route("/about")
def about():
    return render_template("about.html")
@app.route("/user/<username>")
def user_profile(username):
    return f"hello {username}!"
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user_data = {
            "name": request.form["name"],
            "user_id": request.form["user_id"],
            "phone": request.form["phone"],
            "email": request.form["email"],
            "dob": request.form["dob"],
            "comment": request.form["comment"]
        }

        return render_template("dashboard.html", user=user_data)

    return render_template("login.html")
@app.route("/api/data")
def get_data():
    return jsonify({
        "name" : "ditendra",
        "age" : 20
    })
if __name__ == "__main__":
    app.run(debug=True)