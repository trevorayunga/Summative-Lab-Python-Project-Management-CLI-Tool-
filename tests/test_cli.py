import pytest

from pm.cli.main import main
from pm.utils.storage import Store


@pytest.fixture
def run(tmp_path):
    path = str(tmp_path / "data.json")

    def _run(*args):
        return main(["--data", path, *args])

    _run.path = path
    return _run


@pytest.fixture
def seeded(run):
    run("add-user", "--name", "Alex")
    run("add-user", "--name", "Sam")
    run("add-project", "--user", "Alex", "--title", "CLI Tool")
    run("add-task", "--project", "CLI Tool", "--title", "Implement add-task")
    return run


def test_full_workflow(seeded):
    target = ["--project", "CLI Tool", "--title", "Implement add-task"]
    assert seeded("assign-task", *target, "--user", "Sam") == 0
    assert seeded("complete-task", *target) == 0
    store = Store(seeded.path).load()
    assert store.tasks[0].status == "complete"
    assert [u.name for u in store.projects[0].contributors(store)] == ["Sam"]


def test_updates(seeded):
    assert seeded("update-task", "--project", "CLI Tool", "--title",
                  "Implement add-task", "--status", "in-progress") == 0
    assert seeded("update-project", "--project", "CLI Tool", "--title", "Tracker") == 0
    store = Store(seeded.path).load()
    assert store.projects[0].title == "Tracker"
    assert store.tasks[0].status == "in-progress"


def test_list_and_search(seeded, capsys):
    capsys.readouterr()
    assert seeded("list-projects", "--user", "alex", "--search", "cli") == 0
    assert "CLI Tool" in capsys.readouterr().out


@pytest.mark.parametrize("args", [
    ["add-user", "--name", "alex"],
    ["add-project", "--user", "Nobody", "--title", "X"],
    ["add-task", "--project", "Missing", "--title", "X"],
    ["update-project", "--project", "CLI Tool"],
    ["update-project", "--project", "CLI Tool", "--due", "banana"],
])
def test_errors_return_1(seeded, args, capsys):
    assert seeded(*args) == 1
    assert "Error:" in capsys.readouterr().err