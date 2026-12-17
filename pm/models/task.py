from .base import Record


class Task(Record):
    """A unit of work; many users can contribute (many-to-many)."""

    STATUSES = ("pending", "in-progress", "complete")

    def __init__(self, record_id, title, project_id, status="pending",
                 contributor_ids=None):
        super().__init__(record_id)
        self.title = title
        self.project_id = int(project_id)
        self.status = status
        self._contributor_ids = list(contributor_ids or [])

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        self._title = self.require_text(value, "Title")

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value not in self.STATUSES:
            raise ValueError(f"Status must be one of: {', '.join(self.STATUSES)}")
        self._status = value

    @property
    def contributor_ids(self):
        return tuple(self._contributor_ids)

    def add_contributor(self, user):
        if user.id not in self._contributor_ids:
            self._contributor_ids.append(user.id)

    def complete(self):
        self.status = "complete"

    def contributors(self, store):
        return [u for u in store.users if u.id in self._contributor_ids]

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "project_id": self.project_id,
            "status": self.status,
            "contributor_ids": list(self._contributor_ids),
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["id"], data["title"], data["project_id"],
            data.get("status", "pending"), data.get("contributor_ids"),
        )