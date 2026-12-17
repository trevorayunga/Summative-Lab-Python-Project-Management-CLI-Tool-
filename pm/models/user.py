from .person import Person


class User(Person):
    """A developer who owns projects (one-to-many)."""

    def projects(self, store):
        return [p for p in store.projects if p.owner_id == self.id]

    def to_dict(self):
        return {"id": self.id, "name": self.name, "email": self.email}

    @classmethod
    def from_dict(cls, data):
        return cls(data["id"], data["name"], data.get("email", ""))