"""
Logic Tier — todo_service.py

Responsibilities (Single Responsibility Principle):
  - Business rules: validation, state transitions
  - Orchestrates data access via the repository interface

Dependency Inversion Principle:
  - Depends on ITodoRepository (abstraction), not JsonTodoRepository (detail).
    The concrete implementation is injected at startup (see app.py).
"""

import uuid
from typing import List, Optional

from server.data.todo_repository import ITodoRepository, Todo


class ValidationError(Exception):
    """Raised when a todo operation violates a business rule."""


class TodoService:
    MAX_TITLE_LENGTH = 200

    def __init__(self, repository: ITodoRepository) -> None:
        # Dependency injected — no knowledge of which concrete repo is used
        self._repo = repository

    # ------------------------------------------------------------------
    # Queries
    # ------------------------------------------------------------------

    def get_all(self) -> List[Todo]:
        return self._repo.get_all()

    def get_by_id(self, todo_id: str) -> Optional[Todo]:
        return self._repo.get_by_id(todo_id)

    # ------------------------------------------------------------------
    # Commands
    # ------------------------------------------------------------------

    def create(self, title: str) -> Todo:
        self._validate_title(title)
        todo = Todo(id=str(uuid.uuid4()), title=title.strip())
        return self._repo.add(todo)

    def update(
        self,
        todo_id: str,
        title: Optional[str] = None,
        completed: Optional[bool] = None,
    ) -> Optional[Todo]:
        todo = self._repo.get_by_id(todo_id)
        if todo is None:
            return None

        if title is not None:
            self._validate_title(title)
            todo.title = title.strip()

        if completed is not None:
            todo.completed = completed

        return self._repo.update(todo)

    def toggle(self, todo_id: str) -> Optional[Todo]:
        todo = self._repo.get_by_id(todo_id)
        if todo is None:
            return None
        todo.completed = not todo.completed
        return self._repo.update(todo)

    def delete(self, todo_id: str) -> bool:
        return self._repo.delete(todo_id)

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _validate_title(self, title: str) -> None:
        if not title or not title.strip():
            raise ValidationError("Title cannot be empty.")
        if len(title.strip()) > self.MAX_TITLE_LENGTH:
            raise ValidationError(
                f"Title cannot exceed {self.MAX_TITLE_LENGTH} characters."
            )
