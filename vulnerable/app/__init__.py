from flask import Flask
from .models import init_db, seed
from .routes import register_routes

def create_app():
    app = Flask(__name__)
    app.secret_key = "dev-secret"  # fraco (apenas para laboratório)
    init_db()
    seed()
    register_routes(app)
    return app
