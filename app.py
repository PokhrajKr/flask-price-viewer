from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

latest_price = {}


@app.route('/update', methods=['POST'])
def update_price():
    global latest_price
    try:
        latest_price = request.get_json(force=True)
        print("Received JSON:", latest_price)
    except Exception as e:
        print("Error parsing JSON:", e)
        print("Raw data:", request.data)  # <-- shows what EA actually sent
    return "OK"

@app.route('/price')
def get_price():
    return jsonify(latest_price)

if __name__ == "__main__":
    app.run(port=5000)


