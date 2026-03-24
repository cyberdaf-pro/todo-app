"""
API Layer — todo_routes.py

Responsibilities (Single Responsibility Principle):
  - Translate HTTP requests into service calls
  - Translate service results / exceptions into HTTP responses
  - No business logic lives here

Returns a Flask Blueprint so the app factory can register it cleanly.
"""

from flask import Blueprint, jsonify, request

from server.logic.todo_service import TodoService, ValidationError


def create_todo_blueprint(service: TodoService) -> Blueprint:
    bp = Blueprint("todos", __name__)

    # ------------------------------------------------------------------
    # Collection endpoints
    # ------------------------------------------------------------------

    @bp.get("/api/todos")
    def list_todos():
        todos = service.get_all()
        return jsonify([t.to_dict() for t in todos])

    @bp.post("/api/todos")
    def create_todo():
        body = request.get_json(silent=True)
        if body is None:
            return jsonify({"error": "JSON body required."}), 400
        try:
            todo = service.create(body.get("title", ""))
            return jsonify(todo.to_dict()), 201
        except ValidationError as exc:
            return jsonify({"error": str(exc)}), 422

    # ------------------------------------------------------------------
    # Item endpoints
    # ------------------------------------------------------------------

    @bp.get("/api/todos/<todo_id>")
    def get_todo(todo_id: str):
        todo = service.get_by_id(todo_id)
        if todo is None:
            return jsonify({"error": "Todo not found."}), 404
        return jsonify(todo.to_dict())

    @bp.put("/api/todos/<todo_id>")
    def update_todo(todo_id: str):
        body = request.get_json(silent=True)
        if body is None:
            return jsonify({"error": "JSON body required."}), 400
        try:
            todo = service.update(
                todo_id,
                title=body.get("title"),
                completed=body.get("completed"),
            )
            if todo is None:
                return jsonify({"error": "Todo not found."}), 404
            return jsonify(todo.to_dict())
        except ValidationError as exc:
            return jsonify({"error": str(exc)}), 422

    @bp.patch("/api/todos/<todo_id>/toggle")
    def toggle_todo(todo_id: str):
        todo = service.toggle(todo_id)
        if todo is None:
            return jsonify({"error": "Todo not found."}), 404
        return jsonify(todo.to_dict())

    @bp.delete("/api/todos/<todo_id>")
    def delete_todo(todo_id: str):
        if not service.delete(todo_id):
            return jsonify({"error": "Todo not found."}), 404
        return "", 204

    return bp
