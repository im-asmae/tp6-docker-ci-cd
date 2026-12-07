from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("asmae.html")

@app.route("/mypage")
def mypage():
    return render_template("my_page.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)