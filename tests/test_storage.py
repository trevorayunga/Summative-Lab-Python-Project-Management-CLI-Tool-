import pytest

from pm.models import User
from pm.utils.dates import parse_date
from pm.utils.storage import Store, StorageError


def test_missing_file_gives_empty_store(tmp_path):
    assert Store(tmp_path / "none.json").load().users == []


def test_round_trip(tmp_path):
    path = tmp_path / "data.json"
    store = Store(path)
    store.users.append(User(1, "Alex", "alex@example.com"))
    store.save()
    assert Store(path).load().users[0].email == "alex@example.com"


@pytest.mark.parametrize("content", ["{broken", "[]", '{"users": [{}]}'])
def test_bad_file_raises(tmp_path, content):
    path = tmp_path / "data.json"
    path.write_text(content)
    with pytest.raises(StorageError):
        Store(path).load()


@pytest.mark.parametrize("text", ["2027-01-05", "5 Jan 2027", "05/01/2027"])
def test_parse_date(text):
    assert parse_date(text) == "2027-01-05"