from flask import Blueprint, render_template, request, redirect, url_for
from src.models.linked_list import LinkedList

task_routes = Blueprint("task_routes", __name__)

# Shared linked list instance — lives for the entire server session
_tasks = LinkedList()


# ── Pages ──────────────────────────────────────────────────────────────

@task_routes.get("/")
def index():
    """Render the main page with the current state of the linked list."""
    all_tasks = _tasks.traverse()
    done      = sum(1 for t in all_tasks if t["completed"])

    return render_template(
        "index.html",
        tasks=all_tasks,
        count=_tasks.size(),
        done=done,
    )


# ── Mutations (POST forms) ─────────────────────────────────────────────

@task_routes.post("/add")
def add():
    """Append or prepend a new task node to the list."""
    title       = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    position    = request.form.get("position", "append")

    if title:
        if position == "prepend":
            _tasks.prepend(title, description)
        else:
            _tasks.append(title, description)

    return redirect(url_for("task_routes.index"))


@task_routes.post("/delete/<task_id>")
def delete(task_id: str):
    """Remove the node with the given id from the list."""
    _tasks.delete(task_id)
    return redirect(url_for("task_routes.index"))


@task_routes.post("/complete/<task_id>")
def complete(task_id: str):
    """Toggle the completed state of a task node."""
    _tasks.toggle_completed(task_id)
    return redirect(url_for("task_routes.index"))


@task_routes.post("/move/<task_id>")
def move(task_id: str):
    """Move a task node one position up or down in the list."""
    direction = request.form.get("direction", "")
    all_tasks = _tasks.traverse()

    current_index = next(
        (i for i, t in enumerate(all_tasks) if t["id"] == task_id),
        None,
    )

    if current_index is not None:
        if direction == "up" and current_index > 0:
            _tasks.move_to_index(task_id, current_index - 1)
        elif direction == "down" and current_index < _tasks.size() - 1:
            _tasks.move_to_index(task_id, current_index + 1)

    return redirect(url_for("task_routes.index"))