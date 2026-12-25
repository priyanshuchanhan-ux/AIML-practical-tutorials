# Synthetic examples for classroom evaluation only.
def classify(income, debt_ratio):
    return int(income >= 40000 and debt_ratio <= 0.35)

def metrics(actual, predicted):
    if len(actual) != len(predicted):
        raise ValueError("Lengths must match")
    tp = sum(a == p == 1 for a,p in zip(actual,predicted))
    fp = sum(a == 0 and p == 1 for a,p in zip(actual,predicted))
    fn = sum(a == 1 and p == 0 for a,p in zip(actual,predicted))
    precision = tp/(tp+fp) if tp+fp else 0
    recall = tp/(tp+fn) if tp+fn else 0
    f1 = 2*precision*recall/(precision+recall) if precision+recall else 0
    return precision, recall, f1

if __name__ == "__main__":
    data = [(50000,.25,1),(35000,.3,0),(60000,.4,0),(45000,.3,1),(38000,.2,1)]
    actual = [label for _,_,label in data]
    predicted = [classify(i,d) for i,d,_ in data]
    print("Precision, recall, F1:", metrics(actual,predicted))
