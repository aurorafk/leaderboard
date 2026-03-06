import requests
import random

for _ in range(100):
    user_id = random.randint(1, 50)
    score = random.randint(0, 100)
    requests.post(
        "http://localhost:8000/update",
        params={"user_id": user_id, "score": score}
    )
