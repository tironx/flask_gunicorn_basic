from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, World! <br> guicorn --workers=2 --bind=:8000 wsgi:app"