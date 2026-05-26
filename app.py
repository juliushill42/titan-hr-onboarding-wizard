from fastapi import FastAPI
from agent import Agent11
app = FastAPI(title="HR-Onboarding-Wizard")
agent = Agent11()

@app.post("/execute")
async def execute(payload: dict):
    return agent.execute(payload)
