import json
import os

data_dir = 'garbage-dataset'
class_names = sorted(
    [d for d in os.listdir(data_dir) if os.path.isdir(os.path.join(data_dir, d))]
)
class_indices = {name: idx for idx, name in enumerate(class_names)}

with open('class_indices.json', 'w') as f:
    json.dump(class_indices, f, indent=2)

print("Saved class_indices.json:", class_indices)
