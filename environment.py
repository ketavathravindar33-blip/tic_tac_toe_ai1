
class Environment:

    def __init__(self):
        self.board = [
            [' ', ' ', ' '],
            [' ', ' ', ' '],
            [' ', ' ', ' ']
        ]

        self.current_player = 'X'

    def get_board(self):
        return self.board

    def is_valid_move(self, move):

        if move < 0 or move > 8:
            return False

        row = move // 3
        col = move % 3

        return self.board[row][col] == ' '

    def update_board(self, move):

        if self.is_valid_move(move):

            row = move // 3
            col = move % 3

            self.board[row][col] = self.current_player

            self.current_player = (
                'O' if self.current_player == 'X' else 'X'
            )

            return True

        return False

    def check_winner(self):

        lines = []

        lines.extend(self.board)

        lines.append([
            self.board[0][0],
            self.board[1][0],
            self.board[2][0]
        ])

        lines.append([
            self.board[0][1],
            self.board[1][1],
            self.board[2][1]
        ])

        lines.append([
            self.board[0][2],
            self.board[1][2],
            self.board[2][2]
        ])

        lines.append([
            self.board[0][0],
            self.board[1][1],
            self.board[2][2]
        ])

        lines.append([
            self.board[0][2],
            self.board[1][1],
            self.board[2][0]
        ])

        for line in lines:

            if line[0] == line[1] == line[2] != ' ':
                return line[0]

        return None

    def is_draw(self):

        for row in self.board:
            if ' ' in row:
                return False

        return self.check_winner() is None

    def display(self):

        for row in self.board:
            print(" | ".join(
                cell if cell != ' ' else '_'
                for cell in row
            ))
