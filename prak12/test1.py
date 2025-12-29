from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# data sementara (pengganti database)
produk = []

@app.route("/")
def index():
    return render_template("index.html", data=produk)

@app.route("/tambah", methods=["GET", "POST"])
def tambah():
    if request.method == "POST":
        nama = request.form["nama"]
        harga = request.form["harga"]

        produk.append({
            "nama": nama,
            "harga": harga
        })

        return redirect(url_for("index"))

    return render_template("tambah.html")

@app.route("/hapus/<int:id>")
def hapus(id):
    produk.pop(id)
    return redirect(url_for("index"))

