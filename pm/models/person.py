import re

from .base import Record

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class Person(Record):
    """A named person with an optional email address."""

    def __init__(self, record_id, name, email=""):
        super().__init__(record_id)
        self.name = name
        self.email = email

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = self.require_text(value, "Name")

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        value = (value or "").strip()
        if value and not EMAIL_PATTERN.match(value):
            raise ValueError(f"Invalid email address: {value}")
        self._email = value

    def __str__(self):
        return self.name