import os
from flask import Flask

app = Flask(__name__);

host = os.getenv("HOST", "127.0.0.1")
port = int(os.getenv("PORT", 5000))

@app.route("/")
def home():
    return "First Deploy!"

@app.route("/api")
def api():
    return {"status": "ok"}

 