# App factory, database initializaton

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.engine.url import make_url
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError

db = SQLAlchemy()

def create_app():
  app = Flask(__name__, instance_relative_config=True)
  app.config.from_object('app.config.Config')

  db_uri = app.config['SQLALCHEMY_DATABASE_URI']
  print(f"\n Using DB URI: {db_uri}\n")

  try:
    if db_uri.startswith("mysql"):
      print("DB type = MySQL. Ensuring database exists...")
      ensure_mysql_database_exists(db_uri)
    else:
      print("DB type = SQLite. Using default local DB.")
  except Exception as e:
    print(f"Error during DB check/create: {e}")

  try:
    db.init_app(app)
    print("✅ SQLAlchemy initialized")
  except Exception as e:
    print(f"db.init_app failed: {e}")

  from app.routes import register_routes
  register_routes(app)

  try:
    with app.app_context():
      db.create_all()
      print("Tables created")
  except Exception as e:
      print(f"Error creating tables: {e}")

  print("App created successfully\n")

  return app

def ensure_mysql_database_exists(db_uri):
  try:
    # Step 1: Parse full DB URI
    url = make_url(db_uri)
    db_name = url.database

    # Step 2: Manually construct a "no-database" connection URI
    uri_no_db = (
      f"mysql://{url.username}:{url.password}@{url.host}:{url.port or 3306}/mysql"
    )
    print(f"🔍 Connecting to MySQL server without DB: {uri_no_db}")

    # Step 3: Connect to MySQL server (to system DB like 'mysql')
    engine = create_engine(uri_no_db)

    with engine.connect() as conn:
      result = conn.execute(text(f"SHOW DATABASES LIKE '{db_name}'"))
      if not result.first():
        conn.execute(text(f"CREATE DATABASE `{db_name}`"))
        print(f"✅ Created MySQL database: `{db_name}`")
      else:
        print(f"ℹ️ MySQL database `{db_name}` already exists")

  except OperationalError as e:
    print(f"MySQL connection failed (during DB check): {e}")
    raise
  