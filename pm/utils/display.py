"""Table output using rich."""
from rich.console import Console
from rich.markup import escape
from rich.table import Table

console = Console()
errors = Console(stderr=True)


def show_table(title, columns, rows):
    if not rows:
        console.print(f"No {title.lower()} found.", markup=False)
        return
    table = Table(title=escape(title))
    for column in columns:
        table.add_column(column)
    for row in rows:
        table.add_row(*(escape(str(cell)) for cell in row))
    console.print(table)


def success(message):
    console.print(message, style="green", markup=False)


def error(message):
    errors.print(f"Error: {message}", style="bold red", markup=False)