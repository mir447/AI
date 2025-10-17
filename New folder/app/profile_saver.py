import json
from pathlib import Path

def save_student_profile(name, preferences, prediction):
    profile = {
        "name": name,
        "preferences": preferences,
        "predicted_career": prediction
    }
    save_path = Path("student_profiles.json")
    if save_path.exists():
        with open(save_path, "r") as f:
            data = json.load(f)
    else:
        data = []

    data.append(profile)
    with open(save_path, "w") as f:
        json.dump(data, f, indent=4)