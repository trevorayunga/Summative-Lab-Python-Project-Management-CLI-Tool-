"""JSON persistence."""
import json
import logging
import os
import tempfile
from pathlib import Path

from pm.models import Project, Task, User

logger = logging.getLogger(__name__)


class StorageError(Exception):
    """Raised when the data file cannot be read or written."""


class Store:
    """In-memory collections backed by a single JSON file."""

    def __init__(self, path):
        self.path = Path(path)
        self.users = []
        self.projects = []
        self.tasks = []

    def load(self):
        """Load the data file. A missing file means an empty store."""
        if not self.path.exists():
            logger.debug("No data file at %s", self.path)
            return self
        try:
            with open(self.path, encoding="utf-8") as handle:
                data = json.load(handle)
            self.users = [User.from_dict(d) for d in data.get("users", [])]
            self.projects = [Project.from_dict(d) for d in data.get("projects", [])]
            self.tasks = [Task.from_dict(d) for d in data.get("tasks", [])]
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
            raise StorageError(f"Could not read {self.path}: {error}") from error
        return self

    def save(self):
        """Write to a temporary file first so a failure cannot corrupt data."""
        data = {
            "users": [u.to_dict() for u in self.users],
            "projects": [p.to_dict() for p in self.projects],
            "tasks": [t.to_dict() for t in self.tasks],
        }
        temp_name = None
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(
                "w", dir=self.path.parent, delete=False, encoding="utf-8"
            ) as handle:
                temp_name = handle.name
                json.dump(data, handle, indent=2)
            os.replace(temp_name, self.path)
        except OSError as error:
            if temp_name and os.path.exists(temp_name):
                os.remove(temp_name)
            raise StorageError(f"Could not write {self.path}: {error}") from error
        logger.debug("Saved data to %s", self.path)

    @staticmethod
    def next_id(records):
        return max((r.id for r in records), default=0) + 1