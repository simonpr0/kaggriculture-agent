"""Quick local test harness: python local_test.py [agent1] [agent2] [episodeSteps]

agent args can be "random", "pass", "starter", or a path to a .py file (e.g. main.py).
"""

import json
import sys

from kaggle_environments import make


def main():
    agent1 = sys.argv[1] if len(sys.argv) > 1 else "main.py"
    agent2 = sys.argv[2] if len(sys.argv) > 2 else "random"
    steps = int(sys.argv[3]) if len(sys.argv) > 3 else 720

    env = make("kaggriculture", configuration={"episodeSteps": steps}, debug=True)
    env.run([agent1, agent2])

    final = env.steps[-1]
    for i, s in enumerate(final):
        print(f"Player {i} ({[agent1, agent2][i]}): reward={s.reward}, status={s.status}")

    with open("replay.json", "w") as f:
        json.dump(env.toJSON(), f)
    print("Wrote replay.json")


if __name__ == "__main__":
    main()
