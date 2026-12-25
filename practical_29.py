def accuracy(tp, tn, fp, fn):
    if min(tp, tn, fp, fn) < 0:
        raise ValueError("Counts must be nonnegative")
    total = tp+tn+fp+fn
    return (tp+tn)/total if total else 0.0

if __name__ == "__main__":
    print(f"Accuracy: {accuracy(40, 45, 5, 10):.2%}")
