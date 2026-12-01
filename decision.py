
class Decision:

    def __init__(self):
        self.ai = 1
        self.human = -1

    def check_winner(self, state):

        winning_positions = [
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),
            (0, 4, 8),
            (2, 4, 6)
        ]

        for a, b, c in winning_positions:

            if state[a] == state[b] == state[c] != 0:
                return state[a]

        return 0

    def minimax(self, state, is_maximizing):

        winner = self.check_winner(state)

        if winner == self.ai:
            return 10

        if winner == self.human:
            return -10

        if 0 not in state:
            return 0

        if is_maximizing:

            best_score = float('-inf')

            for i in range(9):

                if state[i] == 0:

                    state[i] = self.ai

                    score = self.minimax(state, False)

                    state[i] = 0

                    best_score = max(best_score, score)

            return best_score

        else:

            best_score = float('inf')

            for i in range(9):

                if state[i] == 0:

                    state[i] = self.human

                    score = self.minimax(state, True)

                    state[i] = 0

                    best_score = min(best_score, score)

            return best_score

    def choose_move(self, state):

        best_score = float('-inf')
        best_move = None

        for i in range(9):

            if state[i] == 0:

                state[i] = self.ai

                score = self.minimax(state, False)

                state[i] = 0

                if score > best_score:

                    best_score = score
                    best_move = i

        return best_move
