import { useState } from "react";

export default function TodoItem({ todo, onToggle, onUpdate, onDelete }) {
  const [editing, setEditing] = useState(false);
  const [draft, setDraft] = useState(todo.title);

  function commitEdit() {
    const trimmed = draft.trim();
    if (trimmed && trimmed !== todo.title) {
      onUpdate(todo.id, trimmed);
    } else {
      setDraft(todo.title); // revert if unchanged or empty
    }
    setEditing(false);
  }

  function handleKeyDown(e) {
    if (e.key === "Enter") commitEdit();
    if (e.key === "Escape") {
      setDraft(todo.title);
      setEditing(false);
    }
  }

  return (
    <li className={`todo-item${todo.completed ? " completed" : ""}`}>
      <input
        className="checkbox"
        type="checkbox"
        checked={todo.completed}
        onChange={() => onToggle(todo.id)}
      />

      {editing ? (
        <input
          className="edit-input"
          autoFocus
          value={draft}
          maxLength={200}
          onChange={(e) => setDraft(e.target.value)}
          onBlur={commitEdit}
          onKeyDown={handleKeyDown}
        />
      ) : (
        <span
          className="todo-title"
          onDoubleClick={() => {
            setDraft(todo.title);
            setEditing(true);
          }}
          title="Double-click to edit"
        >
          {todo.title}
        </span>
      )}

      <button
        className="delete-btn"
        onClick={() => onDelete(todo.id)}
        title="Delete"
      >
        ✕
      </button>
    </li>
  );
}
