import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from flask import Flask
from src.routes.task_routes import task_routes


def create_app() -> Flask:
    template_path = os.path.join(BASE_DIR, "src", "templates")
    app = Flask(__name__, template_folder=template_path)
    app.register_blueprint(task_routes)
    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000)