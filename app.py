from flask import Flask, render_template, jsonify
import random
app = Flask(__name__, template_folder="templates", static_folder="static")

CTOS = [
    {"id":1, "nome":"CTO Centro", "latitude":-21.2055, "longitude":-41.8870, "total_portas":16, "portas_ocupadas":12},
    {"id":2, "nome":"CTO Aeroporto", "latitude":-21.1820, "longitude":-41.8640, "total_portas":16, "portas_ocupadas":0},
    {"id":3, "nome":"CTO Boa Vista", "latitude":-21.2145, "longitude":-41.8795, "total_portas":16, "portas_ocupadas":8},
    {"id":4, "nome":"CTO Jardim das Flores", "latitude":-21.1980, "longitude":-41.9000, "total_portas":24, "portas_ocupadas":18},
    {"id":5, "nome":"CTO Nova Era", "latitude":-21.2200, "longitude":-41.8940, "total_portas":12, "portas_ocupadas":12},
    {"id":6, "nome":"CTO São José", "latitude":-21.2100, "longitude":-41.8600, "total_portas":20, "portas_ocupadas":5},
    {"id":7, "nome":"CTO Vila Nova", "latitude":-21.2300, "longitude":-41.8800, "total_portas":16, "portas_ocupadas":16},
    {"id":8, "nome":"CTO Morro Alto", "latitude":-21.1900, "longitude":-41.8950, "total_portas":8, "portas_ocupadas":2}
]

def simulate_status(cto):
    occ = cto["portas_ocupadas"]
    total = cto["total_portas"]
    if occ == 0:
        status = "offline"
    elif occ >= total:
        status = "online"
    else:
        status = random.choice(["partial","online"])
    return status

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/dados")
def dados():
    data = []
    for c in CTOS:
        item = c.copy()
        item["livres"] = max(0, item["total_portas"] - item["portas_ocupadas"])
        item["status"] = simulate_status(item)
        data.append(item)
    return jsonify(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
