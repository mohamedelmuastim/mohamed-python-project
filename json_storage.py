import json

class JsonStorage:
    def __init__(self, filename="data.json"):
        self.filename = filename

    def load(self):
        try:
            with open(self.filename, "r") as file:
                return json.load(file)
        except FileNotFoundError:
            return {"books": []}

    def save(self, data):
        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)
