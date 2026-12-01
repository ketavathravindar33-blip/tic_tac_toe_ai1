
from environment import Environment

env = Environment()

env.update_board(0)
env.update_board(4)
env.update_board(1)

print("Current Board:")
env.display()

print("\nWinner:", env.check_winner())
print("Draw:", env.is_draw())
