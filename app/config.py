import os

class Config:
  SECRET_KEY = os.environ.get("SECRET_KEY", "dev")
  SQLALCHEMY_DATABASE_URI = 'sqlite:///../instance/todo_app.sqlite'
  SQLALCHEMY_TRACK_MODIFICATIONS = False