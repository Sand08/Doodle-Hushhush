import json
import os

STORAGE_FILE = "candidate_solutions.json"

def load_solutions():
    """Load candidate solutions from a JSON file."""
    if os.path.exists(STORAGE_FILE):
        with open(STORAGE_FILE, "r") as f:
            return json.load(f)
    return {}

def save_solutions(solutions):
    """Save candidate solutions to a JSON file."""
    with open(STORAGE_FILE, "w") as f:
        json.dump(solutions, f, indent=2)