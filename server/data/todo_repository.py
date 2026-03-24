
"""
Data Tier — todo_repository.py

Responsibilities (Single Responsibility Principle):
  - Todo entity definition
  - Abstract repository interface (Interface Segregation / Dependency Inversion)
  - JSON-backed concrete repository (Open/Closed: swap for SQL etc. without touching other tiers)
"""

from abc import ABC, abstractmethod
from datetime import datetime, timezone
from typing import List, Optional
import json
import os


class Todo:
    """Represents a single todo item."""

    def __init__(
        self,
        id: str,
        title: str,
        completed: bool = False,
        created_at: Optional[str] = None,
    ):
        self.id = id
        self.title = title
        self.completed = completed
        self.created_at = created_at or datetime.now(timezone.utc).isoformat()

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Todo":
        return cls(
            id=data["id"],
            title=data["title"],
            completed=data.get("completed", False),
            created_at=data.get("created_at"),
        )


class ITodoRepository(ABC):
    """
    Abstract interface for todo persistence (Dependency Inversion Principle).
    The logic tier depends on this abstraction, not on any concrete implementation.
    """

    @abstractmethod
    def get_all(self) -> List[Todo]:
        ...

    @abstractmethod
    def get_by_id(self, todo_id: str) -> Optional[Todo]:
        ...

    @abstractmethod
    def add(self, todo: Todo) -> Todo:
        ...

    @abstractmethod
    def update(self, todo: Todo) -> Optional[Todo]:
        ...

    @abstractmethod
    def delete(self, todo_id: str) -> bool:
        ...


class JsonTodoRepository(ITodoRepository):
    """
    Concrete repository that stores todos in a JSON file.

    Open/Closed Principle: extend by creating a new ITodoRepository subclass
    (e.g. SqlTodoRepository) without modifying this class or any other tier.
    """

    def __init__(self, file_path: str) -> None:
        self._path = file_path
        self._ensure_file_exists()

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _ensure_file_exists(self) -> None:
        if not os.path.exists(self._path):
            self._write([])

    def _read(self) -> List[dict]:
        with open(self._path, "r", encoding="utf-8") as fh:
            return json.load(fh)

    def _write(self, records: List[dict]) -> None:
        with open(self._path, "w", encoding="utf-8") as fh:
            json.dump(records, fh, indent=2, ensure_ascii=False)

    # ------------------------------------------------------------------
    # ITodoRepository implementation
    # ------------------------------------------------------------------

    def get_all(self) -> List[Todo]:
        return [Todo.from_dict(r) for r in self._read()]

    def get_by_id(self, todo_id: str) -> Optional[Todo]:
        for record in self._read():
            if record["id"] == todo_id:
                return Todo.from_dict(record)
        return None

    def add(self, todo: Todo) -> Todo:
        records = self._read()
        records.append(todo.to_dict())
        self._write(records)
        return todo

    def update(self, todo: Todo) -> Optional[Todo]:
        records = self._read()
        for i, record in enumerate(records):
            if record["id"] == todo.id:
                records[i] = todo.to_dict()
                self._write(records)
                return todo
        return None

    def delete(self, todo_id: str) -> bool:
        records = self._read()
        filtered = [r for r in records if r["id"] != todo_id]
        if len(filtered) == len(records):
            return False
        self._write(filtered)
        return True
