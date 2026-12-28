import pickle

with open("config.dat", "rb") as f:
    config = pickle.load(f)

print(config)