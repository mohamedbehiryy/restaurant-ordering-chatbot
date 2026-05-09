import json
import os


def load_json(filename):
    base_dir = os.path.dirname(__file__)
    path = os.path.join(base_dir, "data", filename)
    with open(path, "r") as f:
        return json.load(f)


def load_intents():
    return load_json("intents.json")


def load_topic_config():
    return load_json("topic_config.json")
