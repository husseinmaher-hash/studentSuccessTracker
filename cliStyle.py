from rich.console import Console
from rich.table import Table

console = Console()

def showMessage(message, style="green"):
    console.print(f"[{style}]{message}[/{style}]")



def displayStudents(students, title="Students"):
    if not students:
        showMessage("No students found.", "red")
        return

    table = Table(title=title)

    for column_name in students[0].keys():
        table.add_column(column_name)

    for student in students:
        row_values = []

        for value in student:
            if value is not None:
                row_values.append(str(value))
            else:
                row_values.append("")

        table.add_row(*row_values)

    console.print(table)

