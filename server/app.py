"""
Application factory — wires the three tiers together via dependency injection.

Single Responsibility: only responsible for composing the application.
"""

import os

from flask import Flask, jsonify, send_from_directory

from server.data.todo_repository import JsonTodoRepository
from server.logic.todo_service import TodoService
from server.api.todo_routes import create_todo_blueprint

FRONTEND_DIST = os.path.join(os.path.dirname(__file__), "..", "frontend", "dist")


def create_app(todo_file_path: str) -> Flask:
    # static_folder=None disables Flask's built-in static serving so our
    # catch-all route has full control of every non-API path.
    app = Flask(__name__, static_folder=None)

    dist = os.path.realpath(FRONTEND_DIST)

    # ----- Dependency injection (Dependency Inversion Principle) -----
    repository = JsonTodoRepository(todo_file_path)
    service = TodoService(repository)
    # ----------------------------------------------------------------

    app.register_blueprint(create_todo_blueprint(service))

    # Serve the compiled React SPA for every non-API route
    @app.get("/")
    @app.get("/<path:path>")
    def serve_frontend(path: str = ""):
        candidate = os.path.realpath(os.path.join(dist, path))
        # Serve the real asset if it exists (JS/CSS/images etc.)
        if path and candidate.startswith(dist) and os.path.isfile(candidate):
            return send_from_directory(dist, path)
        # Fall back to index.html so React Router can handle the path
        return send_from_directory(dist, "index.html")

    return app
