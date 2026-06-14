def calculate_average(scores):
    if not scores:
        return 0
    valid_scores = []

    for s in scores:
        if isinstance(s, (int, float)):
            valid_scores.append(s)

    if not valid_scores:
        return 0

    return sum(valid_scores) / len(valid_scores)


def classify_student(avg):
    if avg >= 8:
        return "Giỏi"
    elif avg >= 6.5:
        return "Khá"
    elif avg >= 5:
        return "Trung bình"
    return "Yếu"