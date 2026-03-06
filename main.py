from fastapi import FastAPI
import threading
from leaderboardClass import Leaderboard

app = FastAPI()
leaderboardObj = Leaderboard()

@app.get("/")
def home():
    return {"message": "API working"}

@app.post("/update")
def update(user_id: int, score: int):
    leaderboardObj.update_score(user_id, score)
    return {"status": "updated"}

@app.get("/top")
def top(n: int = 5):
    return leaderboardObj.get_top(n)

@app.get("/leaderboard")
def leaderboard(page : int = 1, size: int = 1, min_score: int = 1, max_score: int = 1):
    paginated_users = leaderboardObj.get_paginated_users(page, size)
    leaderboardObj.filter_users(50, 90)
