from flask import Flask, render_template
from flask_login import LoginManager
from flask_cors import CORS

from config import Config
from models import db, Admin

app = Flask(__name__)
app.config.from_object(Config)

CORS(app, supports_credentials=True)

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return Admin.query.get(int(user_id))


@app.route('/')
def home():
    return render_template("index.html")


from routes import *

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)