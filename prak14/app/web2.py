from flask import Flask, render_template, request
app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/inputnama")
def index2():
    return render_template("index2.html")
@app.route("/tampilnama")
def index3():
    nama = request.args.get("nama_mhs", "flask 2")
    return render_template("index3.html", name1=nama)
if __name__ == '__main__':
    app.run(debug = True)

