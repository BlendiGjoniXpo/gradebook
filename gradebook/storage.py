import os
import json

FILE_PATH = "data/gradebook.json"

def load_data():
    if not os.path.exists(FILE_PATH):
        return {}
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.decoder.JSONDecodeError:
        print(f"Error: {FILE_PATH} is not a valid JSON file")
        return {}

def save_data(data):
    os.makedirs(os.path.dirname(FILE_PATH), exist_ok=True)
    try:
        with open(FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        print(f"Error saving: {e}")