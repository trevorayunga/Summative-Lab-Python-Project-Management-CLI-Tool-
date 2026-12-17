"""Lookups by name or title (case-insensitive)."""


def _match(records, attribute, value):
    wanted = value.strip().casefold()
    return next(
        (r for r in records if getattr(r, attribute).casefold() == wanted), None
    )


def find_user(store, name):
    user = _match(store.users, "name", name)
    if user is None:
        raise ValueError(f"No user named '{name}'")
    return user


def find_project(store, title):
    project = _match(store.projects, "title", title)
    if project is None:
        raise ValueError(f"No project titled '{title}'")
    return project


def find_task(store, project, title):
    task = _match(project.tasks(store), "title", title)
    if task is None:
        raise ValueError(f"No task titled '{title}' in '{project.title}'")
    return task


def ensure_unique(records, attribute, value, label):
    if _match(records, attribute, value):
        raise ValueError(f"{label} '{value.strip()}' already exists")