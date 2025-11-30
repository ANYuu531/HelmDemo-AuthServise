from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route('/login', methods=['POST'])
def login():
    data = request.json
    if data.get('username') == 'admin' and data.get('password') == '1234':
        return jsonify({"token": "fake-jwt-token"}), 200
    return jsonify({"error": "unauthorized"}), 401


@app.route('/health', methods=['GET'])
def health():
    return "auth-service OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
