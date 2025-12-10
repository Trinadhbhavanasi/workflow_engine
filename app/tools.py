# app/tools.py

# These are very simple rule-based tools.
# I wrote them in plain Python so it's easy for me to understand.

import re

def extract_functions(state):
    code = state.get("code", "")
    functions = re.findall(r"def\s+\w+\(", code)
    return {"function_count": len(functions)}

def check_complexity(state):
    code = state.get("code", "")
    score = len(re.findall(r"\b(if|for|while)\b", code))
    return {"complexity": score}

def detect_issues(state):
    code = state.get("code", "")
    lines = code.split("\n")

    too_long = sum(1 for line in lines if len(line) > 80)
    trailing = sum(1 for line in lines if line.rstrip() != line)

    return {
        "issues": too_long + trailing,
        "long_lines": too_long,
        "trailing_spaces": trailing
    }

def suggest_improvements(state):
    score = state.get("quality", 0.3)
    issues = state.get("issues", 0)
    complexity = state.get("complexity", 0)

    # Very simple scoring logic
    if issues == 0 and complexity < 5:
        score += 0.2
    else:
        score += 0.1

    if score > 1:
        score = 1

    return {"quality": score}
