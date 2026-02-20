import json

try:
    with open("config.json") as f:
        config = json.load(f)
        print(config)
except:
    print("config.json topilmadi")
