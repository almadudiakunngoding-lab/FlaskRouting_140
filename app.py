from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


@app.route("/")
def index():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        if username == "admin" and password == "12345":
            return render_template("result.html", username=username, status="Berhasil Login")

        return render_template("login.html", error="Username atau password salah!")

    return render_template("login.html")


if __name__ == "__main__":
    app.run(debug=True)
    