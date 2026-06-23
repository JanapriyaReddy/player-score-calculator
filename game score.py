player_name = input("Enter the player's name: ")
games_played = int(input("Enter the number of games played: "))
total_score = int(input("Enter the total score achieved: "))

average_score = total_score / games_played

print("Player:", player_name)
print("Games Played:", games_played)
print("Total Score:", total_score)
print("Average Score:", average_score)