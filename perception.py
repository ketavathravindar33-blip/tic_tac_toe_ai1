class Perception:

    def __init__(self):
        self.mapping = {
            'X': 1,
            'O': -1,
            ' ': 0
        }

    def observe(self, board):

        if len(board) != 3 or any(len(row) != 3 for row in board):
            raise ValueError("Board must be 3x3")

        state = []

        for row in board:
            for cell in row:
                if cell not in self.mapping:
                    raise ValueError("Invalid board symbol")

                state.append(self.mapping[cell])

        return state


