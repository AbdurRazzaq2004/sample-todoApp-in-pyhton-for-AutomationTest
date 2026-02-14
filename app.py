import os
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from dotenv import load_dotenv
from config import db, get_database_url
from models import Todo

load_dotenv()


def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = get_database_url()
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "default-secret-key")

    db.init_app(app)

    with app.app_context():
        db.create_all()

    # ── Web Routes (HTML) ──────────────────────────────────────────────

    @app.route("/")
    def index():
        """List all todos."""
        todos = Todo.query.order_by(Todo.created_at.desc()).all()
        return render_template("index.html", todos=todos)

    @app.route("/add", methods=["POST"])
    def add_todo():
        """Create a new todo."""
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        if not title:
            flash("Title is required!", "error")
            return redirect(url_for("index"))
        todo = Todo(title=title, description=description)
        db.session.add(todo)
        db.session.commit()
        flash("Todo added successfully!", "success")
        return redirect(url_for("index"))

    @app.route("/toggle/<int:todo_id>")
    def toggle_todo(todo_id):
        """Toggle todo completed status."""
        todo = Todo.query.get_or_404(todo_id)
        todo.completed = not todo.completed
        db.session.commit()
        flash("Todo updated!", "success")
        return redirect(url_for("index"))

    @app.route("/edit/<int:todo_id>", methods=["GET", "POST"])
    def edit_todo(todo_id):
        """Edit an existing todo."""
        todo = Todo.query.get_or_404(todo_id)
        if request.method == "POST":
            title = request.form.get("title", "").strip()
            description = request.form.get("description", "").strip()
            if not title:
                flash("Title is required!", "error")
                return render_template("edit.html", todo=todo)
            todo.title = title
            todo.description = description
            db.session.commit()
            flash("Todo updated successfully!", "success")
            return redirect(url_for("index"))
        return render_template("edit.html", todo=todo)

    @app.route("/delete/<int:todo_id>")
    def delete_todo(todo_id):
        """Delete a todo."""
        todo = Todo.query.get_or_404(todo_id)
        db.session.delete(todo)
        db.session.commit()
        flash("Todo deleted!", "success")
        return redirect(url_for("index"))

    # ── API Routes (JSON) ──────────────────────────────────────────────

    @app.route("/api/todos", methods=["GET"])
    def api_get_todos():
        todos = Todo.query.order_by(Todo.created_at.desc()).all()
        return jsonify([t.to_dict() for t in todos])

    @app.route("/api/todos", methods=["POST"])
    def api_create_todo():
        data = request.get_json()
        if not data or not data.get("title"):
            return jsonify({"error": "Title is required"}), 400
        todo = Todo(title=data["title"], description=data.get("description", ""))
        db.session.add(todo)
        db.session.commit()
        return jsonify(todo.to_dict()), 201

    @app.route("/api/todos/<int:todo_id>", methods=["GET"])
    def api_get_todo(todo_id):
        todo = Todo.query.get_or_404(todo_id)
        return jsonify(todo.to_dict())

    @app.route("/api/todos/<int:todo_id>", methods=["PUT"])
    def api_update_todo(todo_id):
        todo = Todo.query.get_or_404(todo_id)
        data = request.get_json()
        if data.get("title"):
            todo.title = data["title"]
        if "description" in data:
            todo.description = data["description"]
        if "completed" in data:
            todo.completed = data["completed"]
        db.session.commit()
        return jsonify(todo.to_dict())

    @app.route("/api/todos/<int:todo_id>", methods=["DELETE"])
    def api_delete_todo(todo_id):
        todo = Todo.query.get_or_404(todo_id)
        db.session.delete(todo)
        db.session.commit()
        return jsonify({"message": "Todo deleted"}), 200

    return app


if __name__ == "__main__":
    app = create_app()
    host = os.getenv("APP_HOST", "0.0.0.0")
    port = int(os.getenv("APP_PORT", 5000))
    debug = os.getenv("APP_DEBUG", "True").lower() == "true"
    app.run(host=host, port=port, debug=debug)
