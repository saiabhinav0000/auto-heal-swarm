import logging
import random
import time
from flask import Flask, jsonify

app = Flask(__name__)
logging.basicConfig(level=logging.ERROR, format='%(asctime)s - %(name)s - %(levelname)s -%(message)s', handlers=[logging.StreamHandler()])
@app.route('/')
def home():
    error_chance = random.random()
    if error_chance < 0.2:
        error_msg = "[CRITICAL] ConnectionRefusedError: Unable to connect to database at 192.168.1.5:5432. Retrying..."
        app.logger.error(error_msg)
        return jsonify({"status": "error", "message": "Database Error"}), 500
    elif error_chance < 0.4:
        error_msg = "[ERROR] MemoryError: Process ID 4421 exceeded 512MB limit. Heap fragmentation detected."
        app.logger.error(error_msg)
        return jsonify({"status": "error", "message": "Out of Memory"}), 500
    return jsonify({"status": "healthy", "uptime": time.time()}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
