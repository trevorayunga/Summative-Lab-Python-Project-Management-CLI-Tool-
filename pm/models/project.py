from .base import Record


class Project(Record):
    """A project owned by one user and containing many tasks."""

    def __init__(self, record_id, title, owner_id, description="", due_date=None):
        super().__init__(record_id)
        self.title = title
        self.owner_id = int(owner_id)
        self.description = description or ""
        self.due_date = due_date

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        self._title = self.require_text(value, "Title")

    def tasks(self, store):
        return [t for t in store.tasks if t.project_id == self.id]

    def contributors(self, store):
        """Users assigned to any task in this project, without repeats."""
        ids = {i for task in self.tasks(store) for i in task.contributor_ids}
        return [u for u in store.users if u.id in ids]

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "owner_id": self.owner_id,
            "description": self.description,
            "due_date": self.due_date,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["id"], data["title"], data["owner_id"],
            data.get("description", ""), data.get("due_date"),
        )