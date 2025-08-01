  # App factory, database initializaton

import logging
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.engine.url import make_url
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError
from app.config.log_config import setup_logging


db = SQLAlchemy()
logger = logging.getLogger(__name__)

def create_app():
  setup_logging()
  logger.debug("Initializing todo server App...")

  app = Flask(__name__, instance_relative_config=True)
  app.config.from_object("app.config.app_config.Config")

  db_uri = app.config['SQLALCHEMY_DATABASE_URI']
  logger.debug("Raw DB URI: %s", db_uri)

  try:
    if db_uri.startswith("mysql"):
      logger.info("DB type = MySQL. Ensuring database exists...")
      ensure_mysql_database_exists(db_uri)
    else:
      logger.info("DB type = SQLite. Using default local DB.")
  except Exception as e:
    logger.error("Error during DB check/create:", exc_info=True)

  try:
    db.init_app(app)
    logger.info("SQLAlchemy initialized")
  except Exception as e:
    logger.error("db.init_app failed:", exc_info=True)

  from app.routes import register_routes
  register_routes(app)

  try:
    with app.app_context():
      db.create_all()
      logger.info("Tables created")
  except Exception as e:
    logger.error("Error creating tables:", exc_info=True)

  logger.info("App created successfully")

  return app

def ensure_mysql_database_exists(db_uri):
  logger = logging.getLogger(__name__)
  try:
    # Step 1: Parse full DB URI
    url = make_url(db_uri)
    db_name = url.database

    # Step 2: Manually construct a "no-database" connection URI
    uri_no_db = (
      f"mysql://{url.username}:{url.password}@{url.host}:{url.port or 3306}/mysql"
    )
    logger.info("Connecting to MySQL server without DB: %s", str(uri_no_db))

    # Step 3: Connect to MySQL server (to system DB like 'mysql')
    engine = create_engine(uri_no_db)

    with engine.connect() as conn:
      result = conn.execute(text(f"SHOW DATABASES LIKE '{db_name}'"))
      if not result.first():
        conn.execute(text(f"CREATE DATABASE `{db_name}`"))
        logger.info("Created MySQL database: %s", str(db_name))
      else:
        logger.info("MySQL database %s already exists", str(db_name))

  except OperationalError as e:
    logger.error("MySQL connection failed (during DB check):", exc_info=True)
    raise