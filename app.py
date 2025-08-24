from flask import Flask, render_template, request
import requests
import csv

app = Flask(__name__)

# Pobieramy dane z API NBP
url = "http://api.nbp.pl/api/exchangerates/tables/C?format=json"
response = requests.get(url)
data = response.json()[0]  # pierwsza tabela
rates = data["rates"]

# Zapis do pliku CSV
with open("kursy.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(["currency", "code", "bid", "ask"])
    for rate in rates:
        writer.writerow([rate["currency"], rate["code"], rate["bid"], rate["ask"]])

@app.route("/", methods=["GET", "POST"])
def index():
    wynik = None
    if request.method == "POST":
        kod = request.form["waluta"]
        ilosc = float(request.form["ilosc"])
        for rate in rates:
            if rate["code"] == kod:
                koszt = ilosc * rate["ask"]
                wynik = f"{ilosc} {kod} = {koszt:.2f} PLN"
                break
    return render_template("index.html", rates=rates, wynik=wynik)

if __name__ == "__main__":
    app.run(debug=True)