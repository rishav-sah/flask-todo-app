import os
class Config:
  DB_TYPE = os.getenv("DB_TYPE", "sqlite")
  
  if DB_TYPE == "mysql":
    MYSQL_USER = os.getenv("MYSQL_USER", "username")
    MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "password")
    MYSQL_HOST = os.getenv("MYSQL_HOST", "localhost")
    MYSQL_PORT = os.getenv("MYSQL_PORT", "3306")
    MYSQL_DB_NAME = os.getenv("MYSQL_DB_NAME", "todo_app")
    
    SQLALCHEMY_DATABASE_URI = (
      f"mysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB_NAME}"
    )
  else:
    SQLALCHEMY_DATABASE_URI = "sqlite:///../instance/todo_app.sqlite"

  SQLALCHEMY_TRACK_MODIFICATIONS = False
  SECRET_KEY = os.environ.get("SECRET_KEY", "dev")
