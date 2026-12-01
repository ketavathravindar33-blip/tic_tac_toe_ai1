
from perception import Perception
from decision import Decision
from action import Action
from environment import Environment


class Game:

    def __init__(self):
        self.perception = Perception()
        self.decision = Decision()
        self.action = Action()
        self.environment = Environment()

    def display_board(self):
        self.environment.display()

    def play(self):

        print("Welcome to Tic-Tac-Toe!")
        print("You are O. AI is X.")
        print("Positions: 0 to 8")

        while True:

            # AI Turn
            board = self.environment.get_board()
            state = self.perception.observe(board)
            move = self.decision.choose_move(state)

            if move is not None:
                self.action.execute(board, move, 'X')

            print("\nAI Move:")
            self.display_board()

            if self.environment.check_winner() == 'X':
                print("AI Wins!")
                break

            if self.environment.is_draw():
                print("Game Draw!")
                break

            # Human Turn
            try:
                human_move = int(input("\nEnter your position (0-8): "))
            except ValueError:
                print("Enter a valid number.")
                continue

            if not self.environment.is_valid_move(human_move):
                print("Invalid position. Try again.")
                continue

            self.environment.current_player = 'O'
            self.environment.update_board(human_move)
            self.environment.current_player = 'X'

            print("\nYour Move:")
            self.display_board()

            if self.environment.check_winner() == 'O':
                print("You Win!")
                break

            if self.environment.is_draw():
                print("Game Draw!")
                break
