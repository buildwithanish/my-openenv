from fastapi import FastAPI
from env.environment import SupportDeskEnv
from env.models import Action

app = FastAPI()
env = SupportDeskEnv()

@app.post("/reset")
async def reset():
    obs = env.reset()
    return obs.dict()

@app.post("/step")
async def step(action: Action):
    obs, reward, done, info = env.step(action)
    return {
        "observation": obs.dict(),
        "reward": reward.value,
        "done": done,
        "info": info
    }

@app.get("/state")
async def state():
    return env.state()
