import random
import time

def simulate_events(leaderboard):
    for _ in range(20):
        user_id = random.randint(1, 10)
        score = random.randint(0, 100)
        leaderboard.update_score(user_id, score)
        time.sleep(0.1)