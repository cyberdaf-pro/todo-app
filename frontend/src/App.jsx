import { useEffect, useState } from "react";
import AddTodo from "./components/AddTodo";
import TodoList from "./components/TodoList";
import * as api from "./services/todoApi";
import "./App.css";

export default function App() {
  const [todos, setTodos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    api
      .fetchAll()
      .then(setTodos)
      .catch(() => setError("Could not load todos."))
      .finally(() => setLoading(false));
  }, []);

  async function handleAdd(title) {
    try {
      const todo = await api.create(title);
      setTodos((prev) => [...prev, todo]);
    } catch (e) {
      setError(e.message);
    }
  }

  async function handleToggle(id) {
    try {
      const updated = await api.toggle(id);
      setTodos((prev) => prev.map((t) => (t.id === id ? updated : t)));
    } catch {
      setError("Could not update todo.");
    }
  }

  async function handleUpdate(id, title) {
    try {
      const updated = await api.update(id, { title });
      setTodos((prev) => prev.map((t) => (t.id === id ? updated : t)));
    } catch (e) {
      setError(e.message);
    }
  }

  async function handleDelete(id) {
    try {
      await api.remove(id);
      setTodos((prev) => prev.filter((t) => t.id !== id));
    } catch {
      setError("Could not delete todo.");
    }
  }

  const completedCount = todos.filter((t) => t.completed).length;

  return (
    <div className="app">
      <div className="container">
        <h1 className="heading">My Todos</h1>

        {error && (
          <p className="error" onClick={() => setError(null)}>
            {error} <span className="error-dismiss">✕</span>
          </p>
        )}

        <AddTodo onAdd={handleAdd} />

        {loading ? (
          <p className="status-msg">Loading…</p>
        ) : (
          <>
            <TodoList
              todos={todos}
              onToggle={handleToggle}
              onUpdate={handleUpdate}
              onDelete={handleDelete}
            />
            {todos.length > 0 && (
              <p className="stats">
                {completedCount} / {todos.length} completed
              </p>
            )}
          </>
        )}
      </div>
    </div>
  );
}
