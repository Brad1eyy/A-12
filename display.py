from rich import box
from rich.console import Console
from rich.table import Table

def show_table(df):
    console = Console()
    # Gruvbox theme with full borders (reverted from iPhone style)
    table = Table(show_header=True, header_style="bold #fe8019", border_style="#928374", show_lines=True, box=box.SQUARE)

    # Add columns
    for col in df.columns:
        table.add_column(str(col), overflow="fold")

    # Add rows
    for _, row in df.iterrows():
        # Gruvbox foreground #ebdbb2, uppercase everything
        table.add_row(*[f"[#ebdbb2]{str(cell).upper()}[/#ebdbb2]" for cell in row])

    console.print(table)
