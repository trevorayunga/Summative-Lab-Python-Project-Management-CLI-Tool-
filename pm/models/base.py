"""Shared behaviour for all stored records."""


class Record:
    """Base class giving each record a read-only integer id."""

    def __init__(self, record_id):
        self._id = int(record_id)

    @property
    def id(self):
        return self._id

    @staticmethod
    def require_text(value, field):
        """Return value stripped of whitespace, rejecting empty text."""
        value = (value or "").strip()
        if not value:
            raise ValueError(f"{field} cannot be empty")
        return value