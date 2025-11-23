from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    volume = None
    if request.method == "POST":
        try:
            width = float(request.form.get("width"))
            length = float(request.form.get("length"))
            depth = float(request.form.get("depth"))
            volume = width * length * depth
        except (ValueError, TypeError):
            volume = "กรุณาใส่ตัวเลขเท่านั้น"

    return render_template("index.html", volume=volume)