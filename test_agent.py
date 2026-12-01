
from agent import AIAgent

agent = AIAgent()

board = agent.run()

print("AI Agent Output:")

for row in board:
    print(" | ".join(cell if cell != ' ' else '_' for cell in row))
