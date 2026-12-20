import requests
from player import Player
from player_reader import PlayerReader
from player_stats import PlayerStats

def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players"
    reader = PlayerReader(url)
    reader.read_players()
    # players = reader.get_players()

    stats = PlayerStats(reader)

    nation = "FIN"

    players = stats.top_scorers_by_nationality(nation)

    # print("JSON-muotoinen vastaus:")
    # print(response)

    # def sort_by_points(player):
    #     return player.goals + player.assists

    # players = []

    # for player_dict in response:
    #     player = Player(player_dict)
    #     players.append(player)


    # nation_players = filter(
    #    lambda player: player.nationality == nation,
    #    players
    # )

    print(f"Players from {nation}, sorted by points:")

    # sorted_players = sorted(nation_players, reverse=True, key=sort_by_points)
    # sorted_players = sorted(players, reverse=True, key=sort_by_points)

    for player in players:
        print(player)

if __name__ == "__main__":
    main()
