from flask import Flask
import time

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to My DevOps Resilient Flask App!"

# Endpoint to simulate load for testing
@app.route("/stress")
def stress_test():
    # Simulate CPU load
    x = 0
    for i in range(5000000):
        x += i*i
    return "Stress test completed!"

@app.route("/health")
def health():
    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
