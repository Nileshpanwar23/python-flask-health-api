from flask import Flask, jsonify
import os, platform, socket, time

app = Flask(__name__)
STARTED_AT = time.time()

@app.get('/')
def home():
    return jsonify({"project": "Python Flask Health API", "message": "Container is running", "health": "/health", "info": "/info"})

@app.get('/health')
def health():
    return jsonify({"status": "healthy", "service": "python-flask-health-api"}), 200

@app.get('/info')
def info():
    return jsonify({"hostname": socket.gethostname(), "platform": platform.platform(), "python_version": platform.python_version(), "uptime_seconds": round(time.time() - STARTED_AT, 2), "environment": os.getenv("APP_ENV", "development")})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', '5000')))
