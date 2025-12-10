# app/engine.py

# This is my simple workflow engine.
# I tried to keep it very basic so I can understand every part of it.

from typing import Dict, Any, Optional, List
import uuid

class WorkflowEngine:
    def __init__(self):
        # I'm storing the graphs and runs in memory
        # because the assignment doesn't require a database.
        self.graphs = {}
        self.runs = {}

    def add_graph(self, graph_id: str, graph_data: dict):
        self.graphs[graph_id] = graph_data

    async def run_graph(self, graph_id: str, initial_state: dict):
        graph = self.graphs.get(graph_id)

        if graph is None:
            raise ValueError("Graph not found")

        current_node = graph["start"]
        state = initial_state.copy()
        log = []

        # To keep things safe I added a max step limit
        steps = 0

        while current_node is not None:
            steps += 1
            if steps > 50:
                log.append({"node": current_node, "status": "stopped (too many steps)"})
                break

            node_info = graph["nodes"][current_node]
            tool = node_info["tool"]

            # Run the function for this node
            try:
                new_values = tool(state)
                state.update(new_values)
                log.append({"node": current_node, "status": "ok"})
            except Exception as e:
                log.append({"node": current_node, "status": "error", "detail": str(e)})
                break

            # Check if this node has a loop condition
            if "loop" in node_info:
                loop_cfg = node_info["loop"]
                key = loop_cfg["key"]
                threshold = loop_cfg["value"]

                # I made a small loop that repeats the same tool
                for i in range(loop_cfg.get("max_times", 3)):
                    if state.get(key, 0) >= threshold:
                        break
                    new_values = tool(state)
                    state.update(new_values)
                    log.append(
                        {"node": current_node, "status": "loop", "iteration": i + 1}
                    )

            # Basic branching logic
            next_node = node_info.get("next")

            if "branches" in node_info:
                for rule in node_info["branches"]:
                    check_value = state.get(rule["key"])
                    if rule["op"] == "gte" and check_value >= rule["value"]:
                        next_node = rule["go"]
                    if rule["op"] == "lt" and check_value < rule["value"]:
                        next_node = rule["go"]

            current_node = next_node

        # Save run
        run_id = str(uuid.uuid4())
        self.runs[run_id] = {"state": state, "log": log, "graph_id": graph_id}

        return run_id, state, log

    def get_run(self, run_id):
        return self.runs.get(run_id)
