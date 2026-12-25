# Illustrative independent evidence weights in [0, 1].
def rule_confidence(evidence, rule_weight):
    if not all(0 <= x <= 1 for x in [*evidence, rule_weight]):
        raise ValueError("Weights must be between 0 and 1")
    confidence = rule_weight
    for weight in evidence:
        confidence *= weight
    return confidence

if __name__ == "__main__":
    print("Rain confidence:", rule_confidence([0.9, 0.8], 0.85))
