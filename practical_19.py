def posterior(prior, sensitivity, false_positive_rate):
    if not all(0 <= p <= 1 for p in (prior, sensitivity, false_positive_rate)):
        raise ValueError("Probabilities must be between 0 and 1")
    evidence = sensitivity * prior + false_positive_rate * (1 - prior)
    if evidence == 0:
        raise ValueError("Evidence has zero probability")
    return sensitivity * prior / evidence

if __name__ == "__main__":
    print("P(positive | disease):", 0.95)
    print("P(disease | positive):", round(posterior(0.01, 0.95, 0.05), 4))
