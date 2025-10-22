import os
import json
import logging

"""Implements persistence layer to load and save data from/in json file"""

FILE_PATH = "data/gradebook.json"

def load_data():
    if not os.path.exists(FILE_PATH):
        logging.info(f"{FILE_PATH} not found. Starting with empty data.")
        return {"students": [], "courses": [], "enrollments": []}

    try:
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)

        logging.info(f"Data loaded successfully from {FILE_PATH}")
        return data

    except json.decoder.JSONDecodeError:
        logging.error(f"{FILE_PATH} is not a valid JSON file.")
        print(f"Error: {FILE_PATH} is not a valid JSON file")
        return {"students": [], "courses": [], "enrollments": []}

def save_data(data, filepath="data/gradebook.json"):
    try:
        with open(filepath, "w") as f:
            json.dump(data, f, indent=4)
        logging.info(f"Data saved successfully to {filepath}")
    except Exception as e:
        logging.error(f"Error saving data to {filepath}: {e}")