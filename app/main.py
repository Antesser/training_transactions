import os
from fastapi import FastAPI
from app.students.router import router as router_students

script_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(script_dir)
path_to_json = os.path.join(parent_dir, "users.json")


app = FastAPI()


@app.get("/")
async def main_page():
    return {"msg": "hello there"}


# @app.get("/users")
# async def get_all_users(user_id: Optional[str] = None):
#     users = json_to_dict(path_to_json)
#     if user_id:
#         return User(*[user for user in users if user.get("id") == user_id])
#     return users


# @app.post("/registration/")
# async def register_user(user: User):
#     return {"message": "Registration went oks", "user": user}

app.include_router(router_students)