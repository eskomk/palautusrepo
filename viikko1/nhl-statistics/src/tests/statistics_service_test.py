import unittest
from statistics_service import SortBy, StatisticsService
from player import Player

class PlayerReaderStub:
    def get_players(self):
        return [
            Player("Semenko", "EDM", 4, 12),  #  4+12 = 16
            Player("Lemieux", "PIT", 45, 54), # 45+54 = 99
            Player("Kurri",   "EDM", 37, 53), # 37+53 = 90
            Player("Yzerman", "DET", 42, 56), # 42+56 = 98
            Player("Gretzky", "EDM", 35, 89)  # 35+89 = 124
        ]

class TestStatisticsService(unittest.TestCase):
    def setUp(self):
        # annetaan StatisticsService-luokan oliolle "stub"-luokan olio
        self.stats = StatisticsService(
            PlayerReaderStub()
        )

    def test_search_palauttaa_oikean_pelaajan(self):
        player = self.stats.search("Kurri")

        self.assertEqual(player.name, "Kurri")
        self.assertEqual(player.team, "EDM")
        self.assertEqual(player.goals, 37)
        self.assertEqual(player.assists, 53)

    def test_search_palauttaa_none_jos_pelaajaa_ei_loydy(self):
        player = self.stats.search("Selänne")

        self.assertEqual(player, None)

    def test_team_palauttaa_oikean_maaran_pelaajia(self):
        players = self.stats.team("EDM")

        self.assertEqual(len(players), 3)

    def test_top_points_palauttaa_oikean_maaran_pelaajia(self, sort_by=SortBy.POINTS):
        players = self.stats.top(3, sort_by)

        self.assertEqual(len(players), 3)

    def test_top_points_palauttaa_oikeat_pelaajat(self, sort_by=SortBy.POINTS): 
        players = self.stats.top(3, sort_by)

        self.assertEqual(players[0].name, "Gretzky")
        self.assertEqual(players[1].name, "Lemieux")
        self.assertEqual(players[2].name, "Yzerman")

    def test_top_goals_palauttaa_oikeat_pelaajat(self, sort_by=SortBy.GOALS):
        players = self.stats.top(3, sort_by)

        self.assertEqual(players[0].name, "Lemieux")
        self.assertEqual(players[1].name, "Yzerman")
        self.assertEqual(players[2].name, "Kurri")

    def test_top_assists_palauttaa_oikeat_pelaajat(self, sort_by=SortBy.ASSISTS):
        players = self.stats.top(3, sort_by)

        self.assertEqual(players[0].name, "Gretzky")
        self.assertEqual(players[1].name, "Yzerman")
        self.assertEqual(players[2].name, "Lemieux")
