from flask import Flask, jsonify

app = Flask(__name__)

# function: home
@app.route("/")
def home():
    return jsonify({
        "status": "ok",
        "message": "Flask app is running"
    })

# function: health
@app.route("/health")
def health():
    return jsonify({
        "healthy": True
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)