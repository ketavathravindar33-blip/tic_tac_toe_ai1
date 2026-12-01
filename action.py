
class Action:

    def execute(self, board, move, symbol='X'):

        if move is None:
            return board

        row = move // 3
        col = move % 3

        if board[row][col] == ' ':
            board[row][col] = symbol

        return board
