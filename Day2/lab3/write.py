import pickle

config = {
    "loc1": {"city": "blr", "vals": [10, 20, 30]},
    "loc2": {"city": "chn", "vals": [40, 50, 60]}
}

with open("config.dat", "wb") as f:
    pickle.dump(config, f)

print("Dictionary stored successfully")