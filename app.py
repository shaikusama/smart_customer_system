from flask import Flask, render_template, request, jsonify
import json
from model import predict_customer

app = Flask(__name__)

FILE = "customers.json"

# READ DATA
def load_data():
    with open(FILE, "r") as f:
        return json.load(f)

# SAVE DATA
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")

# GET ALL CUSTOMERS
@app.route("/customers", methods=["GET"])
def get_customers():
    data = load_data()
    return jsonify(data)

# ADD CUSTOMER
@app.route("/add", methods=["POST"])
def add_customer():
    data = load_data()

    customer = request.json

    customer["prediction"] = predict_customer(
        int(customer["age"]),
        int(customer["salary"]),
        int(customer["spending"])
    )

    customer["id"] = len(data) + 1

    data.append(customer)
    save_data(data)

    return jsonify({"message": "Customer Added Successfully"})

# UPDATE CUSTOMER
@app.route("/update/<int:id>", methods=["PUT"])
def update_customer(id):
    data = load_data()

    updated = request.json

    for customer in data:
        if customer["id"] == id:
            customer["name"] = updated["name"]
            customer["age"] = updated["age"]
            customer["salary"] = updated["salary"]
            customer["spending"] = updated["spending"]

            customer["prediction"] = predict_customer(
                int(updated["age"]),
                int(updated["salary"]),
                int(updated["spending"])
            )

    save_data(data)

    return jsonify({"message": "Customer Updated"})

# DELETE CUSTOMER
@app.route("/delete/<int:id>", methods=["DELETE"])
def delete_customer(id):
    data = load_data()

    data = [customer for customer in data if customer["id"] != id]

    save_data(data)

    return jsonify({"message": "Customer Deleted"})

if __name__ == "__main__":
    app.run(debug=True)