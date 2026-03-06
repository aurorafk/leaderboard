
## -- Deterministic ranking logic --
# We define ranking rules:
# Higher score wins
# Earlier timestamp wins
# Lower user_id wins

# compare scores
# update only if higher
# {'Alice': {'score': 40, 'timestamp': 1771723445.834666}}

import time
import threading

class Leaderboard:
    def __init__(self):
        self.users = {}  # user_id → {score, timestamp}
        self.lock = threading.Lock()
    
    # {'Alice': {'score': 40, 'timestamp': 1771723445.834666}}
    def update_score(self, user_id, score):
        with self.lock:
                if user_id in self.users:
                    if self.users[user_id]["score"] > score:
                        pass
                    else:
                        self.users[user_id]["score"] = score
                        self.users[user_id]["timestamp"] = time.time()        
                else:
                     self.users[user_id] = {
                                "score": score,
                                "timestamp": time.time()
                            }
    
    def filter_users(self, min_score=None, max_score=None, grades=None):
    # min_score, max_score, grades are optional
        filtered = {}
        for name, data in self.users.items():
            if min_score is not None and data["score"] < min_score:
                continue
            if max_score is not None and data["score"] > max_score:
                continue
            filtered[name] = data
        return filtered
    
    def get_paginated_users(self, page=1, size=10):
        with self.lock:
            sorted_users = self.__get_sorted()
            start = (page - 1) * size
            end = start + size
        return sorted_users[start:end]              

    def __get_sorted(self):
        with self.lock:
            sorted_users = sorted(
                self.users.items(),
                key=lambda item: (
                    -item[1]["score"],  # higher score first
                    item[1]["timestamp"], # earlier wins
                    item[0]              # user_id ascending
                )
            )
        return sorted_users

    def get_top(self, n=5):
        with self.lock:
            sorted_users = self.__get_sorted()
        return sorted_users[:n]
