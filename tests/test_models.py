import pytest

from pm.models import Person, Task, User


def test_user_inherits_person():
    assert isinstance(User(1, "Alex"), Person)


@pytest.mark.parametrize("name,email", [("  ", ""), ("Alex", "not-an-email")])
def test_invalid_user_rejected(name, email):
    with pytest.raises(ValueError):
        User(1, name, email)


def test_task_status_and_completion():
    task = Task(1, "Write docs", 1)
    task.complete()
    assert task.status == "complete"
    with pytest.raises(ValueError):
        task.status = "done"


def test_contributor_added_once():
    task = Task(1, "Write docs", 1)
    user = User(1, "Alex")
    task.add_contributor(user)
    task.add_contributor(user)
    assert task.contributor_ids == (1,)