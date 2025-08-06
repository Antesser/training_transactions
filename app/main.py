import os
from typing import Optional
from fastapi import FastAPI
from utils import json_to_dict

script_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(script_dir)
path_to_json = os.path.join(parent_dir, "users.json")


app = FastAPI()


@app.get("/")
def main_page():
    return {"msg": "hello there"}


@app.get("/users")
def get_all_users(user_id: Optional[str] = None):
    users = json_to_dict(path_to_json)
    if user_id:
        return [user for user in users if user.get("id") == user_id]
    return users
