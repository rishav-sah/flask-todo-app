# App factory, database initializaton

from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
  app = Flask(__name__, instance_relative_config=True)
  app.config.from_object('app.config.Config')

  db.init_app(app)

  from app.routes import register_routes
  register_routes(app)

  with app.app_context():
    db.create_all()

  return app