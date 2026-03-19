class Node:
    """
    Represents a single element in the linked list.
    Holds task data and a manual reference to the next node.
    """

    def __init__(self, task_id: str, title: str, description: str = ""):
        self.task_id: str        = task_id
        self.title: str          = title
        self.description: str    = description
        self.completed: bool     = False
        self.next: "Node | None" = None

    def to_dict(self) -> dict:
        return {
            "id":          self.task_id,
            "title":       self.title,
            "description": self.description,
            "completed":   self.completed,
        }

    def __repr__(self) -> str:
        status = "✓" if self.completed else "○"
        return f"Node({status} {self.task_id!r}: {self.title!r})"