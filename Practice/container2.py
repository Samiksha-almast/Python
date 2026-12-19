#Container class example 2
class Player:
 def __init__(self, name):
 self.name = name
class Team:
 def __init__(self):
 self.players = []
 def add_player(self, player):
 self.players.append(player)
 def display_team(self):
 for p in self.players:
 print(p.name)
team = Team()
team.add_player(Player("Virat"))
team.add_player(Player("Rohit"))
team.add_player(Player("Hardik"))
team.display_team()