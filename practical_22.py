from math import prod

prior = {"rain": 0.3, "sunny": 0.7}
likelihood = {
    "rain": {"high_humidity": 0.85, "warm": 0.4},
    "sunny": {"high_humidity": 0.25, "warm": 0.8},
}

def predict(observations):
    # Conditional independence is assumed for these observations.
    weights = {weather: p * prod(likelihood[weather][o] for o in set(observations))
               for weather, p in prior.items()}
    total = sum(weights.values())
    return {weather: p / total for weather, p in weights.items()}

if __name__ == "__main__":
    print(predict(["high_humidity", "warm"]))
