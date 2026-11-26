import json
from jsonschema import validate

# Load schema
with open("schemas/storyboard.schema.json", encoding="utf-8") as file:
    schema = json.load(file)

# Sample valid storyboard
storyboard = {
    "project": {
        "title": "The Last Signal",
        "duration_seconds": 120
    }
}

# Validate
validate(instance=storyboard, schema=schema)

print("Storyboard validation successful!")