"""
Entry point — runs the Flask server.
Flask serves both the REST API and the compiled React frontend.
"""

import os

from server.app import create_app

if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    todo_file = os.path.join(base_dir, "todolist.json")

    app = create_app(todo_file_path=todo_file)
    print("  Todo app running → http://localhost:8080")
    app.run(debug=True, port=8080)
