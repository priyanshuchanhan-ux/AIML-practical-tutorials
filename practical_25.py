from sklearn.naive_bayes import GaussianNB

# Two numerical features: hours studied and attendance percentage.
X = [[1, 55], [2, 60], [3, 70], [6, 85], [7, 90], [8, 95]]
y = ["fail", "fail", "fail", "pass", "pass", "pass"]

if __name__ == "__main__":
    model = GaussianNB().fit(X, y)
    sample = [[5, 78]]
    print("Prediction:", model.predict(sample)[0])
    print("Probabilities:", dict(zip(model.classes_, model.predict_proba(sample)[0])))
