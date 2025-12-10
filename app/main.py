# app/main.py

from fastapi import FastAPI, HTTPException
from app.engine import WorkflowEngine
import app.tools as tools

app = FastAPI()

engine = WorkflowEngine()

# I’m registering one sample graph here (Code Review Mini-Agent).
@app.on_event("startup")
def setup_graph():
    graph = {
        "start": "extract",
        "nodes": {
            "extract": {
                "tool": tools.extract_functions,
                "next": "complexity"
            },
            "complexity": {
                "tool": tools.check_complexity,
                "next": "issues"
            },
            "issues": {
                "tool": tools.detect_issues,
                "next": "improve"
            },
            "improve": {
                "tool": tools.suggest_improvements,
                "loop": {
                    "key": "quality",
                    "value": 0.8,
                    "max_times": 3
                },
                "branches": [
                    {"key": "quality", "op": "gte", "value": 0.8, "go": None},
                    {"key": "quality", "op": "lt", "value": 0.8, "go": "improve"}
                ]
            }
        }
    }
    engine.add_graph("code_review", graph)


@app.post("/graph/run")
async def run_graph(graph_id: str, state: dict):
    try:
        run_id, final_state, log = await engine.run_graph(graph_id, state)
        return {"run_id": run_id, "state": final_state, "log": log}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/graph/state/{run_id}")
async def get_state(run_id: str):
    data = engine.get_run(run_id)
    if not data:
        raise HTTPException(status_code=404, detail="Run not found")
    return data

@app.get("/")
def home():
    return {"message": "Workflow Engine is running"}
