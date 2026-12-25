def predict(attendance, internal):
    if not 0 <= attendance <= 100 or not 0 <= internal <= 100:
        raise ValueError("Scores must be percentages")
    if attendance < 75:
        return "Attendance requirement not met"
    if internal >= 80: return "Likely distinction"
    if internal >= 40: return "Likely pass"
    return "At risk"

if __name__ == "__main__":
    print(predict(85, 72))
