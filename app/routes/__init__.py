# Blueprint registration
from app.routes.todos import todos_bp

def register_routes(app):
  app.register_blueprint(todos_bp, url_prefix='/api/todos')