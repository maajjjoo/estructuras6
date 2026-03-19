import uuid
from src.models.node import Node


class LinkedList:
    """
    Singly linked list implemented entirely from scratch.
    No Python built-in list, deque, or data structure library is used.
    Every operation traverses the chain of Node objects manually.
    """

    def __init__(self):
        self.head: Node | None = None
        self._size: int = 0

    # ── Private helpers ────────────────────────────────────────────────

    def _new_id(self) -> str:
        return str(uuid.uuid4())[:8]

    def _find(self, task_id: str) -> tuple["Node | None", "Node | None"]:
        """
        Traverse the list looking for task_id.
        Returns (previous_node, target_node).
        If the target is the head, previous is None.
        If not found, both are None.
        """
        prev    = None
        current = self.head

        while current is not None:
            if current.task_id == task_id:
                return prev, current
            prev    = current
            current = current.next

        return None, None

    def _node_at(self, index: int) -> "Node | None":
        """Return the node at a zero-based index, or None if out of range."""
        if index < 0 or index >= self._size:
            return None

        current = self.head
        steps   = 0

        while current is not None:
            if steps == index:
                return current
            current = current.next
            steps  += 1

        return None

    # ── Insertion ──────────────────────────────────────────────────────

    def append(self, title: str, description: str = "") -> Node:
        """Insert a new node at the tail of the list — O(n)."""
        node = Node(self._new_id(), title, description)

        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = node

        self._size += 1
        return node

    def prepend(self, title: str, description: str = "") -> Node:
        """Insert a new node at the head of the list — O(1)."""
        node      = Node(self._new_id(), title, description)
        node.next = self.head
        self.head = node
        self._size += 1
        return node

    # ── Deletion ───────────────────────────────────────────────────────

    def delete(self, task_id: str) -> bool:
        """
        Unlink and remove the node with the given task_id.
        Returns True if removed, False if not found — O(n).
        """
        prev, target = self._find(task_id)

        if target is None:
            return False

        if prev is None:
            self.head = target.next
        else:
            prev.next = target.next

        target.next  = None
        self._size  -= 1
        return True

    # ── Update ─────────────────────────────────────────────────────────

    def toggle_completed(self, task_id: str) -> bool:
        """
        Flip the completed flag of a task node.
        Returns True if the node was found — O(n).
        """
        _, target = self._find(task_id)
        if target is None:
            return False
        target.completed = not target.completed
        return True

    # ── Reorder ────────────────────────────────────────────────────────

    def move_to_index(self, task_id: str, new_index: int) -> bool:
        """
        Detach a node from its current position and reinsert it
        at new_index (zero-based). Returns True on success — O(n).
        """
        if new_index < 0 or new_index >= self._size:
            return False

        prev, target = self._find(task_id)
        if target is None:
            return False

        # Step 1 — detach the node
        if prev is None:
            self.head = target.next
        else:
            prev.next = target.next

        target.next  = None
        self._size  -= 1

        # Step 2 — reinsert at the desired position
        if new_index == 0:
            target.next = self.head
            self.head   = target
        else:
            predecessor = self._node_at(new_index - 1)
            if predecessor is None:
                current = self.head
                while current.next is not None:
                    current = current.next
                current.next = target
            else:
                target.next      = predecessor.next
                predecessor.next = target

        self._size += 1
        return True

    # ── Traversal / query ──────────────────────────────────────────────

    def traverse(self) -> list[dict]:
        """Walk head → tail and return an ordered list of task dicts — O(n)."""
        result  = []
        current = self.head

        while current is not None:
            result.append(current.to_dict())
            current = current.next

        return result

    def find(self, task_id: str) -> dict | None:
        """Return the task dict for a given id, or None — O(n)."""
        _, target = self._find(task_id)
        return target.to_dict() if target else None

    def size(self)     -> int:  return self._size
    def is_empty(self) -> bool: return self._size == 0

    def __repr__(self) -> str:
        parts   = []
        current = self.head
        while current is not None:
            parts.append(repr(current))
            current = current.next
        chain = " → ".join(parts) if parts else "(empty)"
        return f"LinkedList[{self._size}]: {chain}"