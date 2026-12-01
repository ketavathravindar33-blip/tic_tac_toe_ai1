
from decision import Decision

ai = Decision()

state = [
    1, 1, 0,
    -1, -1, 0,
    0, 0, 0
]

move = ai.choose_move(state)

print("Best Move:", move)
