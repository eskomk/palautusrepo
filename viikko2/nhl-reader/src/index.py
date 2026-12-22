import requests
from player import Player
from player_reader import PlayerReader
from player_stats import PlayerStats

from console import console
# from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt

seasons = ["2018-19", "2019-20", "2020-21", "2021-22", "2022-23", "2023-24", "2024-25", "2025-26", "2026-27"]

def main():

    season = Prompt.ask("[i]Season:[/i]", choices=seasons, default="2025-26", case_sensitive=False)

    url = f"https://studies.cs.helsinki.fi/nhlstats/{season}/players"

    reader = PlayerReader(url)
    reader.read_players()

    stats = PlayerStats(reader)

    player_nats = stats.get_player_nationalities()

    nation = "FIN"

    nation = Prompt.ask("[i]Nationality:[/i]", choices=player_nats, default=nation, case_sensitive=False)

    players = stats.top_scorers_by_nationality(nation)

    table = Table(title=f"Players from {nation}, sorted by points")
    table.add_column("Name", justify="left", style="cyan", no_wrap=True)
    table.add_column("Team", justify="left", style="magenta")
    table.add_column("Goals", justify="right", style="green")
    table.add_column("Assists", justify="right", style="green")
    table.add_column("Points", justify="right", style="green")

    for player in players:
        table.add_row(player.name, player.team, str(player.goals), str(player.assists), str(player.goals + player.assists))

    console.print(table)

if __name__ == "__main__":
    main()
