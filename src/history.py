import json
import os
from datetime import datetime

HISTORY_FILE = "history.json"


def save_history(prompt, style, negative_prompt):

    record = {
        "prompt": prompt,
        "style": style,
        "negative_prompt": negative_prompt,
        "timestamp": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    }

    history = []

    if os.path.exists(HISTORY_FILE):

        with open(HISTORY_FILE, "r") as f:

            try:
                history = json.load(f)
            except:
                history = []

    history.append(record)

    with open(HISTORY_FILE, "w") as f:
        json.dump(
            history,
            f,
            indent=4
        )


def get_history():

    if not os.path.exists(HISTORY_FILE):
        return []

    with open(HISTORY_FILE, "r") as f:
        return json.load(f)