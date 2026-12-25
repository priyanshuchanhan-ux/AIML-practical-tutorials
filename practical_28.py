import numpy as np
from sklearn.tree import DecisionTreeClassifier

if __name__ == "__main__":
    rng = np.random.default_rng(42)
    x = rng.uniform(-1, 1, (300, 2))
    truth = (x[:, 0]**2 + x[:, 1]**2 < 0.5).astype(int)
    test_x, test_y = x[200:], truth[200:]
    for depth in [1, 3, 8, None]:
        predictions = []
        for _ in range(50):
            sample = rng.integers(0, 200, 200)
            labels = truth[sample].copy()
            flips = rng.random(len(labels)) < 0.15
            labels[flips] = 1 - labels[flips]
            model = DecisionTreeClassifier(max_depth=depth, random_state=42)
            model.fit(x[sample], labels)
            predictions.append(model.predict_proba(test_x)[:, 1])
        predictions = np.array(predictions)
        bias2 = np.mean((predictions.mean(axis=0) - test_y)**2)
        variance = predictions.var(axis=0).mean()
        print(f"Depth {depth}: bias^2={bias2:.4f}, variance={variance:.4f}")
