from rich import print
from rich.console import Console
from rich.table import Table

console = Console()

print("[bold green]Rich instalado com sucesso![/bold green] :rocket:")

tabela = Table(title="Exemplo Rich")
tabela.add_column("Recurso", style="cyan")
tabela.add_column("Status", style="green")

tabela.add_row("Tabelas", "OK")
tabela.add_row("Cores e Emojis", "OK")

console.print(tabela)
