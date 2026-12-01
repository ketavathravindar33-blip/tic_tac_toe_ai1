
from perception import Perception
from decision import Decision
from action import Action
from environment import Environment


class AIAgent:

    def __init__(self):

        self.perception = Perception()
        self.decision = Decision()
        self.action = Action()
        self.environment = Environment()

    def run(self):

        board = self.environment.get_board()

        state = self.perception.observe(board)

        move = self.decision.choose_move(state)

        if move is not None:
            self.action.execute(board, move, 'X')

        return board
