from player import Player

class PlayerReader:
     def __init__(self, url):
         self.url = url
         self.players = []
 
     def read_players(self):
         import requests
         response = requests.get(self.url)
         data = response.json()
 
         for player_dict in data:
             player = Player(player_dict)
             self.players.append(player)

     def get_players(self):
         return self.players
