import os
import json
from datetime import datetime

DATA_DIR = "data"
HISTORY_FILE = os.path.join(DATA_DIR, "history.json")

def init_history():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    if not os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "w") as f:
            json.dump({}, f)

def save_to_history(username, domain, input_data, generated_result):
    init_history()
    with open(HISTORY_FILE, "r") as f:
        history = json.load(f)
        
    if username not in history:
        history[username] = []
        
    entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "domain": domain,
        "input_data": input_data,
        "result": generated_result
    }
    
    history[username].append(entry)
    
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f)

def get_user_history(username):
    init_history()
    with open(HISTORY_FILE, "r") as f:
        history = json.load(f)
    return history.get(username, [])
