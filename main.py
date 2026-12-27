import json
from fastapi import FastAPI
from rd_client import redis_client


app =FastAPI()

users = {
  1: {
    "id":101,
    "name":"sharon",
    "email":"sharon@gmail.com"
  },
  2 : {
    "id":102,
    "name":"shine",
    "email":"shine@gmail.com"
  },
  3 : {
    "id":103,
    "name":"anna",
    "email":"anna@gmail.com"
  },
}

@app.get("/")
async def root():
  return{
    "message":"FASTAPI + REDIS"
  }

@app.get("/health/redis")
async def redis_health():

  try:
    await redis_client.ping()
    return {"message":"Redis Healthy"}
  except Exception:
    return {"message":"Redi Unhealthy"}


@app.get("/users/{user_id}")
async def get_user(user_id:int):
  cache_key = f"user: {user_id}"

  cache_data = await redis_client.get(cache_key)

  if cache_data:
    print("Cache Hit")
    return json.loads(cache_data)

  print("Cache Miss")

  user = users.get(user_id)

  if not user:
    return {"message":"user not found"}

  await redis_client.set(
    cache_key,
    json.dumps(user),
    ex=120
  )
  return user