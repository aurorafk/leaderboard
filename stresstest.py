import threading
from leaderboardClass import Leaderboard
import random

leaderboard = Leaderboard()

def simulate_user():
    for _ in range(1000):
        leaderboard.update_score(
            "Alice",
            random.randint(0, 100)
        )

threads = []

for _ in range(20):
    t = threading.Thread(target=simulate_user)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Final state:", leaderboard.users)
