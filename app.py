from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/tailieu")
def tailieu():
    return render_template("tailieu.html")

@app.route("/tracnghiem")
def tracnghiem():
    return render_template("tracnghiem.html")

@app.route("/mindmap")
def mindmap():
    return render_template("mindmap.html")

@app.route("/ghichu")
def ghichu():
    return render_template("ghichu.html")

if __name__ == "__main__":
    app.run(debug=True)