from flask import Flask, jsonify
import redis
import os

app = Flask(__name__)
redis_host = os.getenv("REDIS_HOST", "redis")
db = redis.Redis(host=redis_host, port=6379, decode_responses=True)

@app.route("/api/hits")
def hits():
    count = db.incr("hits")
    return jsonify({"status": "ok", "service": "python-backend", "hits": count})

@app.route("/health")
def health():
    return "OK\n", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
