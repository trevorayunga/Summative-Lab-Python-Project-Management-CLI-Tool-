# Project Management CLI

A command-line tracker for users, projects and tasks, saved to a JSON file.

## Setup

Requires Python 3.10 or newer.

```bash
pip install pipenv
pipenv install --dev
pipenv shell
```

Without Pipenv: `pip install -r requirements.txt`

## Usage

```bash
python main.py add-user --name "Alex" --email alex@example.com
python main.py add-user --name "Sam"
python main.py add-project --user "Alex" --title "CLI Tool" --due 2027-01-31
python main.py add-task --project "CLI Tool" --title "Implement add-task" --assign "Sam"
python main.py assign-task --project "CLI Tool" --title "Implement add-task" --user "Alex"
python main.py update-task --project "CLI Tool" --title "Implement add-task" --status in-progress
python main.py complete-task --project "CLI Tool" --title "Implement add-task"
python main.py update-project --project "CLI Tool" --description "Team tracker"
python main.py list-users
python main.py list-projects --user "Alex" --search cli
python main.py list-tasks --status complete
```

Run `python main.py --help` or `python main.py <command> --help` for all options.
Use `--data FILE` (or the `PM_DATA` variable) to change the data file, and
`--debug` for debug logs. Both options go before the command.

## Structure

| Path | Purpose |
|---|---|
| `pm/models/` | `Record` → `Person` → `User`; `Project`, `Task` |
| `pm/cli/` | Argument parsing and command handlers |
| `pm/utils/` | Storage, lookups, date parsing, display |
| `data/tracker.json` | Sample data |
| `tests/` | pytest tests |

A user has many projects and a project has many tasks. Users and tasks are
many-to-many through each task's contributor list.

## Testing

```bash
pytest
```

## Known limitations

- No authentication; anyone running the tool acts as administrator.
- There are no delete commands.
- Two simultaneous writes can overwrite each other.