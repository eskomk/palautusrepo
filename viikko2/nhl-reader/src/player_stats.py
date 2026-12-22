class PlayerStats:
    def __init__(self, player_reader):
        self.players = player_reader.get_players()

    def top_scorers_by_nationality(self, nationality):
        players_of_nationality = filter(
            lambda player: player.nationality == nationality,
            self.players
        )

        sorted_players = sorted(
            players_of_nationality,
            reverse=True,
            key=lambda player: player.goals + player.assists
        )

        # return list(sorted_players)
        return sorted_players

    def get_player_nationalities(self):
        nationalities = set()
        for player in self.players:
            if player.nationality in nationalities:
                continue
            nationalities.add(player.nationality)

        return sorted(nationalities)